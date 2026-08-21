#!/usr/bin/env python3
"""
AWS Cost Calculator - Công cụ tính toán chi phí AWS
Hỗ trợ tính toán chi phí cho các dịch vụ AWS phổ biến
"""

import json
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class ServiceCost:
    service_name: str
    monthly_cost: float
    details: Dict
    region: str


class AWSPricing:
    """Bảng giá AWS cho các dịch vụ phổ biến (USD/tháng)"""
    
    def __init__(self, region: str = "us-east-1"):
        self.region = region
        
        self.ec2_pricing = {
            "us-east-1": {
                "t3.micro": 0.0104 * 730,
                "t3.small": 0.0208 * 730,
                "t3.medium": 0.0416 * 730,
                "t3.large": 0.0832 * 730,
                "t3.xlarge": 0.1664 * 730,
                "t3.2xlarge": 0.3328 * 730,
                "m5.large": 0.096 * 730,
                "m5.xlarge": 0.192 * 730,
                "m5.2xlarge": 0.384 * 730,
                "m5.4xlarge": 0.768 * 730,
                "c5.large": 0.085 * 730,
                "c5.xlarge": 0.17 * 730,
                "c5.2xlarge": 0.34 * 730,
                "r5.large": 0.126 * 730,
                "r5.xlarge": 0.252 * 730,
                "r5.2xlarge": 0.504 * 730,
            },
            "ap-southeast-1": {
                "t3.micro": 0.0116 * 730,
                "t3.small": 0.0232 * 730,
                "t3.medium": 0.0464 * 730,
                "t3.large": 0.0928 * 730,
                "t3.xlarge": 0.1856 * 730,
                "t3.2xlarge": 0.3712 * 730,
                "m5.large": 0.107 * 730,
                "m5.xlarge": 0.214 * 730,
                "m5.2xlarge": 0.428 * 730,
                "m5.4xlarge": 0.856 * 730,
                "c5.large": 0.095 * 730,
                "c5.xlarge": 0.19 * 730,
                "c5.2xlarge": 0.38 * 730,
                "r5.large": 0.141 * 730,
                "r5.xlarge": 0.282 * 730,
                "r5.2xlarge": 0.564 * 730,
            }
        }
        
        self.rds_pricing = {
            "us-east-1": {
                "db.t3.micro": 0.017 * 730,
                "db.t3.small": 0.034 * 730,
                "db.t3.medium": 0.068 * 730,
                "db.t3.large": 0.136 * 730,
                "db.m5.large": 0.171 * 730,
                "db.m5.xlarge": 0.342 * 730,
                "db.m5.2xlarge": 0.684 * 730,
                "db.r5.large": 0.24 * 730,
                "db.r5.xlarge": 0.48 * 730,
            },
            "ap-southeast-1": {
                "db.t3.micro": 0.019 * 730,
                "db.t3.small": 0.038 * 730,
                "db.t3.medium": 0.076 * 730,
                "db.t3.large": 0.152 * 730,
                "db.m5.large": 0.191 * 730,
                "db.m5.xlarge": 0.382 * 730,
                "db.m5.2xlarge": 0.764 * 730,
                "db.r5.large": 0.268 * 730,
                "db.r5.xlarge": 0.536 * 730,
            }
        }
        
        self.s3_pricing_per_gb = {
            "us-east-1": 0.023,
            "ap-southeast-1": 0.025,
        }
        
        self.ebs_pricing_per_gb = {
            "gp3": {
                "us-east-1": 0.08,
                "ap-southeast-1": 0.088,
            },
            "gp2": {
                "us-east-1": 0.10,
                "ap-southeast-1": 0.11,
            },
            "io2": {
                "us-east-1": 0.125,
                "ap-southeast-1": 0.138,
            }
        }
        
        self.lambda_pricing = {
            "requests_per_million": 0.20,
            "gb_second": 0.0000166667,
        }
        
        self.data_transfer_pricing = {
            "out_to_internet_per_gb": {
                "first_10_tb": 0.09,
                "next_40_tb": 0.085,
                "next_100_tb": 0.07,
                "over_150_tb": 0.05,
            }
        }

    def get_ec2_price(self, instance_type: str) -> float:
        region_prices = self.ec2_pricing.get(self.region, self.ec2_pricing["us-east-1"])
        return region_prices.get(instance_type, 0.0)

    def get_rds_price(self, instance_type: str) -> float:
        region_prices = self.rds_pricing.get(self.region, self.rds_pricing["us-east-1"])
        return region_prices.get(instance_type, 0.0)

    def get_s3_price_per_gb(self) -> float:
        return self.s3_pricing_per_gb.get(self.region, self.s3_pricing_per_gb["us-east-1"])

    def get_ebs_price_per_gb(self, volume_type: str) -> float:
        return self.ebs_pricing_per_gb.get(volume_type, {}).get(
            self.region, 
            self.ebs_pricing_per_gb.get(volume_type, {})["us-east-1"]
        )


class AWSCostCalculator:
    """Calculator chính để tính toán chi phí AWS"""
    
    def __init__(self, region: str = "us-east-1"):
        self.region = region
        self.pricing = AWSPricing(region)
        self.services: List[ServiceCost] = []
    
    def add_ec2_instance(self, instance_type: str, count: int = 1, 
                        name: str = "", hours_per_month: int = 730) -> ServiceCost:
        """Thêm EC2 instance vào tính toán"""
        price_per_hour = self.pricing.get_ec2_price(instance_type) / 730
        monthly_cost = price_per_hour * hours_per_month * count
        
        service = ServiceCost(
            service_name=f"EC2 - {name or instance_type}",
            monthly_cost=monthly_cost,
            details={
                "instance_type": instance_type,
                "count": count,
                "hours_per_month": hours_per_month,
                "price_per_hour": round(price_per_hour, 4)
            },
            region=self.region
        )
        self.services.append(service)
        return service
    
    def add_rds_instance(self, instance_type: str, engine: str = "mysql",
                        storage_gb: int = 100, multi_az: bool = False,
                        name: str = "") -> ServiceCost:
        """Thêm RDS instance vào tính toán"""
        base_cost = self.pricing.get_rds_price(instance_type)
        storage_cost = storage_gb * 0.115
        
        if multi_az:
            base_cost *= 2
        
        monthly_cost = base_cost + storage_cost
        
        service = ServiceCost(
            service_name=f"RDS - {name or engine}",
            monthly_cost=monthly_cost,
            details={
                "instance_type": instance_type,
                "engine": engine,
                "storage_gb": storage_gb,
                "multi_az": multi_az,
                "instance_cost": round(base_cost, 2),
                "storage_cost": round(storage_cost, 2)
            },
            region=self.region
        )
        self.services.append(service)
        return service
    
    def add_s3_storage(self, storage_gb: float, name: str = "") -> ServiceCost:
        """Thêm S3 storage vào tính toán"""
        price_per_gb = self.pricing.get_s3_price_per_gb()
        monthly_cost = storage_gb * price_per_gb
        
        service = ServiceCost(
            service_name=f"S3 Storage - {name or 'Default'}",
            monthly_cost=monthly_cost,
            details={
                "storage_gb": storage_gb,
                "price_per_gb": price_per_gb
            },
            region=self.region
        )
        self.services.append(service)
        return service
    
    def add_ebs_volume(self, size_gb: int, volume_type: str = "gp3",
                      count: int = 1, name: str = "") -> ServiceCost:
        """Thêm EBS volume vào tính toán"""
        price_per_gb = self.pricing.get_ebs_price_per_gb(volume_type)
        monthly_cost = size_gb * price_per_gb * count
        
        service = ServiceCost(
            service_name=f"EBS - {name or volume_type}",
            monthly_cost=monthly_cost,
            details={
                "size_gb": size_gb,
                "volume_type": volume_type,
                "count": count,
                "price_per_gb": price_per_gb
            },
            region=self.region
        )
        self.services.append(service)
        return service
    
    def add_lambda(self, requests_per_month: int, avg_duration_ms: int,
                  memory_mb: int = 128, name: str = "") -> ServiceCost:
        """Thêm Lambda function vào tính toán"""
        requests_millions = requests_per_month / 1_000_000
        request_cost = requests_millions * self.pricing.lambda_pricing["requests_per_million"]
        
        gb_seconds = (requests_per_month * (avg_duration_ms / 1000) * (memory_mb / 1024))
        compute_cost = gb_seconds * self.pricing.lambda_pricing["gb_second"]
        
        monthly_cost = request_cost + compute_cost
        
        service = ServiceCost(
            service_name=f"Lambda - {name or 'Function'}",
            monthly_cost=monthly_cost,
            details={
                "requests_per_month": requests_per_month,
                "avg_duration_ms": avg_duration_ms,
                "memory_mb": memory_mb,
                "request_cost": round(request_cost, 4),
                "compute_cost": round(compute_cost, 4)
            },
            region=self.region
        )
        self.services.append(service)
        return service
    
    def add_data_transfer(self, gb_out_to_internet: float, name: str = "") -> ServiceCost:
        """Thêm data transfer cost vào tính toán"""
        cost = 0.0
        remaining = gb_out_to_internet
        
        pricing = self.pricing.data_transfer_pricing["out_to_internet_per_gb"]
        
        if remaining > 0:
            first_tier = min(remaining, 10 * 1024)
            cost += first_tier * pricing["first_10_tb"]
            remaining -= first_tier
        
        if remaining > 0:
            second_tier = min(remaining, 40 * 1024)
            cost += second_tier * pricing["next_40_tb"]
            remaining -= second_tier
        
        if remaining > 0:
            third_tier = min(remaining, 100 * 1024)
            cost += third_tier * pricing["next_100_tb"]
            remaining -= third_tier
        
        if remaining > 0:
            cost += remaining * pricing["over_150_tb"]
        
        service = ServiceCost(
            service_name=f"Data Transfer - {name or 'Out to Internet'}",
            monthly_cost=cost,
            details={
                "gb_out_to_internet": gb_out_to_internet
            },
            region=self.region
        )
        self.services.append(service)
        return service
    
    def get_total_cost(self) -> float:
        """Tính tổng chi phí"""
        return sum(service.monthly_cost for service in self.services)
    
    def generate_report(self, project_name: str = "AWS Project") -> Dict:
        """Tạo báo cáo chi phí chi tiết"""
        total = self.get_total_cost()
        
        report = {
            "project_name": project_name,
            "region": self.region,
            "generated_at": datetime.now().isoformat(),
            "total_monthly_cost_usd": round(total, 2),
            "services": [
                {
                    "name": service.service_name,
                    "cost": round(service.monthly_cost, 2),
                    "percentage": round((service.monthly_cost / total * 100) if total > 0 else 0, 1),
                    "details": service.details
                }
                for service in sorted(self.services, key=lambda x: x.monthly_cost, reverse=True)
            ]
        }
        
        return report
    
    def print_summary(self, project_name: str = "AWS Project"):
        """In ra báo cáo tóm tắt"""
        report = self.generate_report(project_name)
        
        print("\n" + "="*70)
        print(f"BÁO CÁO CHI PHÍ AWS - {report['project_name']}")
        print("="*70)
        print(f"Region: {report['region']}")
        print(f"Ngày tạo: {report['generated_at']}")
        print("-"*70)
        
        for service in report['services']:
            print(f"\n{service['name']}")
            print(f"  Chi phí: ${service['cost']:,.2f}/tháng ({service['percentage']}%)")
            print(f"  Chi tiết: {json.dumps(service['details'], indent=4)}")
        
        print("\n" + "="*70)
        print(f"TỔNG CHI PHÍ: ${report['total_monthly_cost_usd']:,.2f}/tháng")
        print(f"DỰ TÍNH NĂM: ${report['total_monthly_cost_usd'] * 12:,.2f}/năm")
        print("="*70 + "\n")
    
    def export_to_json(self, filename: str, project_name: str = "AWS Project"):
        """Export báo cáo ra file JSON"""
        report = self.generate_report(project_name)
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        print(f"Đã export báo cáo ra {filename}")


def main():
    """Ví dụ sử dụng"""
    print("AWS Cost Calculator - Ví dụ sử dụng\n")
    
    calculator = AWSCostCalculator(region="ap-southeast-1")
    
    calculator.add_ec2_instance("t3.medium", count=2, name="Web Server")
    calculator.add_ec2_instance("t3.large", count=1, name="App Server")
    
    calculator.add_rds_instance(
        instance_type="db.t3.medium",
        engine="PostgreSQL",
        storage_gb=200,
        multi_az=True,
        name="Production DB"
    )
    
    calculator.add_s3_storage(storage_gb=500, name="Media Files")
    
    calculator.add_ebs_volume(size_gb=100, volume_type="gp3", count=3, name="App Storage")
    
    calculator.add_lambda(
        requests_per_month=5_000_000,
        avg_duration_ms=200,
        memory_mb=256,
        name="API Handler"
    )
    
    calculator.add_data_transfer(gb_out_to_internet=1000, name="CDN Egress")
    
    calculator.print_summary(project_name="My Web Application")
    
    calculator.export_to_json("aws_cost_estimate.json", project_name="My Web Application")


if __name__ == "__main__":
    main()
