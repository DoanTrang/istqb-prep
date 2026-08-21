#!/usr/bin/env python3
"""
CLI Tool cho AWS Cost Calculator
Sử dụng: python cli.py [options]
"""

import argparse
import json
from aws_cost_calculator import AWSCostCalculator


def load_config(config_file: str) -> dict:
    """Load cấu hình từ file JSON"""
    with open(config_file, 'r', encoding='utf-8') as f:
        return json.load(f)


def calculate_from_config(config_file: str):
    """Tính toán chi phí từ file cấu hình"""
    config = load_config(config_file)
    
    region = config.get('region', 'us-east-1')
    project_name = config.get('project_name', 'AWS Project')
    
    calculator = AWSCostCalculator(region=region)
    
    for ec2 in config.get('ec2_instances', []):
        calculator.add_ec2_instance(
            instance_type=ec2['instance_type'],
            count=ec2.get('count', 1),
            name=ec2.get('name', ''),
            hours_per_month=ec2.get('hours_per_month', 730)
        )
    
    for rds in config.get('rds_instances', []):
        calculator.add_rds_instance(
            instance_type=rds['instance_type'],
            engine=rds.get('engine', 'mysql'),
            storage_gb=rds.get('storage_gb', 100),
            multi_az=rds.get('multi_az', False),
            name=rds.get('name', '')
        )
    
    for s3 in config.get('s3_buckets', []):
        calculator.add_s3_storage(
            storage_gb=s3['storage_gb'],
            name=s3.get('name', '')
        )
    
    for ebs in config.get('ebs_volumes', []):
        calculator.add_ebs_volume(
            size_gb=ebs['size_gb'],
            volume_type=ebs.get('volume_type', 'gp3'),
            count=ebs.get('count', 1),
            name=ebs.get('name', '')
        )
    
    for lambda_func in config.get('lambda_functions', []):
        calculator.add_lambda(
            requests_per_month=lambda_func['requests_per_month'],
            avg_duration_ms=lambda_func['avg_duration_ms'],
            memory_mb=lambda_func.get('memory_mb', 128),
            name=lambda_func.get('name', '')
        )
    
    for transfer in config.get('data_transfers', []):
        calculator.add_data_transfer(
            gb_out_to_internet=transfer['gb_out_to_internet'],
            name=transfer.get('name', '')
        )
    
    calculator.print_summary(project_name=project_name)
    
    output_file = config.get('output_file', 'cost_report.json')
    calculator.export_to_json(output_file, project_name=project_name)
    
    return calculator


def interactive_mode():
    """Chế độ tương tác để nhập thông tin"""
    print("\n" + "="*70)
    print("AWS COST CALCULATOR - INTERACTIVE MODE")
    print("="*70 + "\n")
    
    project_name = input("Tên dự án: ").strip() or "My AWS Project"
    
    print("\nChọn AWS Region:")
    print("1. us-east-1 (N. Virginia)")
    print("2. ap-southeast-1 (Singapore)")
    region_choice = input("Lựa chọn (1-2) [1]: ").strip() or "1"
    region = "us-east-1" if region_choice == "1" else "ap-southeast-1"
    
    calculator = AWSCostCalculator(region=region)
    
    print("\n" + "-"*70)
    print("THÊM DỊCH VỤ (nhấn Enter để bỏ qua)")
    print("-"*70)
    
    while True:
        print("\n--- EC2 Instances ---")
        instance_type = input("Instance type (vd: t3.medium) [skip]: ").strip()
        if not instance_type:
            break
        count = int(input("Số lượng [1]: ").strip() or "1")
        name = input("Tên (optional): ").strip()
        calculator.add_ec2_instance(instance_type, count=count, name=name)
        
        more = input("Thêm EC2 nữa? (y/n) [n]: ").strip().lower()
        if more != 'y':
            break
    
    while True:
        print("\n--- RDS Instances ---")
        instance_type = input("Instance type (vd: db.t3.medium) [skip]: ").strip()
        if not instance_type:
            break
        engine = input("Database engine [mysql]: ").strip() or "mysql"
        storage = int(input("Storage GB [100]: ").strip() or "100")
        multi_az = input("Multi-AZ? (y/n) [n]: ").strip().lower() == 'y'
        name = input("Tên (optional): ").strip()
        calculator.add_rds_instance(instance_type, engine=engine, 
                                    storage_gb=storage, multi_az=multi_az, name=name)
        
        more = input("Thêm RDS nữa? (y/n) [n]: ").strip().lower()
        if more != 'y':
            break
    
    print("\n--- S3 Storage ---")
    s3_storage = input("Tổng dung lượng S3 (GB) [0]: ").strip()
    if s3_storage and float(s3_storage) > 0:
        calculator.add_s3_storage(float(s3_storage))
    
    print("\n--- Lambda Functions ---")
    lambda_requests = input("Số requests/tháng [0]: ").strip()
    if lambda_requests and int(lambda_requests) > 0:
        duration = int(input("Thời gian xử lý trung bình (ms) [200]: ").strip() or "200")
        memory = int(input("Memory (MB) [128]: ").strip() or "128")
        calculator.add_lambda(int(lambda_requests), duration, memory)
    
    print("\n--- Data Transfer ---")
    data_out = input("Data transfer ra Internet (GB/tháng) [0]: ").strip()
    if data_out and float(data_out) > 0:
        calculator.add_data_transfer(float(data_out))
    
    print("\n" + "="*70)
    calculator.print_summary(project_name=project_name)
    
    save = input("\nLưu báo cáo? (y/n) [y]: ").strip().lower()
    if save != 'n':
        filename = input("Tên file [cost_report.json]: ").strip() or "cost_report.json"
        calculator.export_to_json(filename, project_name=project_name)


def main():
    parser = argparse.ArgumentParser(
        description='AWS Cost Calculator - Công cụ tính toán chi phí AWS',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ví dụ sử dụng:
  python cli.py --interactive
  python cli.py --config my_project.json
  python cli.py --example
        """
    )
    
    parser.add_argument(
        '--config', '-c',
        help='File cấu hình JSON chứa thông tin dự án'
    )
    
    parser.add_argument(
        '--interactive', '-i',
        action='store_true',
        help='Chế độ tương tác để nhập thông tin'
    )
    
    parser.add_argument(
        '--example', '-e',
        action='store_true',
        help='Chạy ví dụ mẫu'
    )
    
    args = parser.parse_args()
    
    if args.interactive:
        interactive_mode()
    elif args.config:
        calculate_from_config(args.config)
    elif args.example:
        from aws_cost_calculator import main as example_main
        example_main()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
