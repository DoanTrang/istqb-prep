#!/usr/bin/env python3
"""
So sánh chi phí giữa nhiều scenarios khác nhau
Usage: python compare_scenarios.py config1.json config2.json [config3.json ...]
"""

import sys
import json
from aws_cost_calculator import AWSCostCalculator


def load_and_calculate(config_file: str):
    """Load config và tính toán chi phí"""
    with open(config_file, 'r', encoding='utf-8') as f:
        config = json.load(f)
    
    region = config.get('region', 'us-east-1')
    project_name = config.get('project_name', 'Project')
    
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
    
    return {
        'project_name': project_name,
        'region': region,
        'config_file': config_file,
        'calculator': calculator,
        'total_cost': calculator.get_total_cost()
    }


def print_comparison(scenarios):
    """In bảng so sánh"""
    print("\n" + "="*100)
    print("SO SÁNH CHI PHÍ AWS GIỮA CÁC SCENARIOS")
    print("="*100 + "\n")
    
    max_name_len = max(len(s['project_name']) for s in scenarios)
    
    print(f"{'Project':<{max_name_len}}  {'Region':<20}  {'Chi phí/tháng':>15}  {'Chi phí/năm':>15}  {'%'}")
    print("-" * 100)
    
    total_all = sum(s['total_cost'] for s in scenarios)
    
    for scenario in sorted(scenarios, key=lambda x: x['total_cost']):
        name = scenario['project_name']
        region = scenario['region']
        monthly = scenario['total_cost']
        yearly = monthly * 12
        percentage = (monthly / total_all * 100) if total_all > 0 else 0
        
        print(f"{name:<{max_name_len}}  {region:<20}  ${monthly:>14,.2f}  ${yearly:>14,.2f}  {percentage:>5.1f}%")
    
    print("-" * 100)
    print(f"{'TỔNG CỘNG':<{max_name_len}}  {'':20}  ${total_all:>14,.2f}  ${total_all*12:>14,.2f}")
    print("="*100 + "\n")
    
    print("CHI TIẾT TỪNG SCENARIO:")
    print("-" * 100)
    
    for i, scenario in enumerate(scenarios, 1):
        print(f"\n{i}. {scenario['project_name']} ({scenario['config_file']})")
        print(f"   Region: {scenario['region']}")
        print(f"   Chi phí: ${scenario['total_cost']:,.2f}/tháng")
        
        services = scenario['calculator'].services
        if services:
            print(f"   Dịch vụ sử dụng:")
            for service in sorted(services, key=lambda x: x.monthly_cost, reverse=True)[:5]:
                print(f"     - {service.service_name}: ${service.monthly_cost:,.2f}")
            if len(services) > 5:
                print(f"     - ... và {len(services) - 5} dịch vụ khác")


def compare_regions_for_same_config(config_file: str):
    """So sánh chi phí giữa các regions cho cùng một config"""
    regions = ["us-east-1", "ap-southeast-1"]
    
    scenarios = []
    
    for region in regions:
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        config['region'] = region
        project_name = config.get('project_name', 'Project')
        
        calculator = AWSCostCalculator(region=region)
        
        for ec2 in config.get('ec2_instances', []):
            calculator.add_ec2_instance(
                instance_type=ec2['instance_type'],
                count=ec2.get('count', 1),
                name=ec2.get('name', '')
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
        
        scenarios.append({
            'project_name': f"{project_name} ({region})",
            'region': region,
            'config_file': config_file,
            'calculator': calculator,
            'total_cost': calculator.get_total_cost()
        })
    
    print("\n" + "="*100)
    print(f"SO SÁNH CHI PHÍ GIỮA CÁC REGIONS - {config.get('project_name')}")
    print("="*100 + "\n")
    
    print_comparison(scenarios)
    
    if len(scenarios) >= 2:
        diff = scenarios[1]['total_cost'] - scenarios[0]['total_cost']
        diff_pct = (diff / scenarios[0]['total_cost'] * 100) if scenarios[0]['total_cost'] > 0 else 0
        print(f"\nChênh lệch chi phí:")
        print(f"  {scenarios[1]['region']} đắt hơn {scenarios[0]['region']}: ${abs(diff):,.2f}/tháng ({abs(diff_pct):.1f}%)")


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python compare_scenarios.py config1.json config2.json [config3.json ...]")
        print("  python compare_scenarios.py --regions config.json")
        print("\nExamples:")
        print("  python compare_scenarios.py examples/startup_mvp.json examples/ecommerce_project.json")
        print("  python compare_scenarios.py --regions examples/startup_mvp.json")
        sys.exit(1)
    
    if sys.argv[1] == '--regions':
        if len(sys.argv) < 3:
            print("Error: --regions requires a config file")
            sys.exit(1)
        compare_regions_for_same_config(sys.argv[2])
    else:
        scenarios = []
        for config_file in sys.argv[1:]:
            try:
                scenario = load_and_calculate(config_file)
                scenarios.append(scenario)
            except Exception as e:
                print(f"Error loading {config_file}: {e}")
                sys.exit(1)
        
        print_comparison(scenarios)


if __name__ == "__main__":
    main()
