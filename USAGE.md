# AWS Cost Calculator - Usage Guide

## Cách sử dụng đầy đủ

### 1. Chạy ví dụ mẫu

```bash
# Chạy ví dụ có sẵn trong code
python3 aws_cost_calculator.py

# Hoặc qua CLI
python3 cli.py --example
```

### 2. Chế độ Interactive

```bash
python3 cli.py --interactive
```

Chương trình sẽ hỏi:
- Tên dự án
- AWS Region (us-east-1 hoặc ap-southeast-1)
- Thông tin từng dịch vụ EC2, RDS, S3, Lambda, Data Transfer
- Có muốn lưu báo cáo không

### 3. Sử dụng file config

```bash
# Tạo file config từ template
cp examples/template.json my_project.json

# Sửa file my_project.json theo nhu cầu

# Chạy calculator
python3 cli.py --config my_project.json
```

### 4. Chạy các ví dụ có sẵn

```bash
# Startup MVP (~$46/tháng)
python3 cli.py --config examples/startup_mvp.json

# E-commerce Project (~$432/tháng)
python3 cli.py --config examples/ecommerce_project.json

# Enterprise App (~$5,281/tháng)
python3 cli.py --config examples/enterprise_app.json
```

### 5. So sánh nhiều scenarios

```bash
# So sánh 3 scenarios với nhau
python3 compare_scenarios.py \
  examples/startup_mvp.json \
  examples/ecommerce_project.json \
  examples/enterprise_app.json
```

### 6. So sánh giữa các regions

```bash
# So sánh chi phí cho cùng 1 config giữa us-east-1 và ap-southeast-1
python3 compare_scenarios.py --regions examples/startup_mvp.json
```

## Cấu trúc File Config

### Format JSON đầy đủ

```json
{
  "project_name": "Tên dự án của bạn",
  "region": "ap-southeast-1",
  "output_file": "output_filename.json",
  
  "ec2_instances": [
    {
      "instance_type": "t3.medium",
      "count": 2,
      "name": "Web Server",
      "hours_per_month": 730
    }
  ],
  
  "rds_instances": [
    {
      "instance_type": "db.t3.medium",
      "engine": "PostgreSQL",
      "storage_gb": 200,
      "multi_az": true,
      "name": "Production DB"
    }
  ],
  
  "s3_buckets": [
    {
      "storage_gb": 500,
      "name": "Media Files"
    }
  ],
  
  "ebs_volumes": [
    {
      "size_gb": 100,
      "volume_type": "gp3",
      "count": 3,
      "name": "App Storage"
    }
  ],
  
  "lambda_functions": [
    {
      "requests_per_month": 5000000,
      "avg_duration_ms": 200,
      "memory_mb": 256,
      "name": "API Handler"
    }
  ],
  
  "data_transfers": [
    {
      "gb_out_to_internet": 1000,
      "name": "CDN Traffic"
    }
  ]
}
```

### Các trường bắt buộc

- **project_name**: Tên dự án
- **region**: AWS region ("us-east-1" hoặc "ap-southeast-1")

### Các section optional

Nếu không cần dịch vụ nào, có thể bỏ qua section đó hoặc để array rỗng `[]`.

## Các Instance Types

### EC2

**General Purpose (T3 - Burstable):**
- t3.micro, t3.small, t3.medium
- t3.large, t3.xlarge, t3.2xlarge

**General Purpose (M5):**
- m5.large, m5.xlarge, m5.2xlarge, m5.4xlarge

**Compute Optimized (C5):**
- c5.large, c5.xlarge, c5.2xlarge

**Memory Optimized (R5):**
- r5.large, r5.xlarge, r5.2xlarge

### RDS

- db.t3.micro, db.t3.small, db.t3.medium, db.t3.large
- db.m5.large, db.m5.xlarge, db.m5.2xlarge
- db.r5.large, db.r5.xlarge

**Engines hỗ trợ:** mysql, postgresql, mariadb, oracle, sqlserver

### EBS Volume Types

- **gp3**: General Purpose SSD (khuyên dùng)
- **gp2**: General Purpose SSD (cũ)
- **io2**: Provisioned IOPS (cao cấp)

## Sử dụng trong Python Code

### Import

```python
from aws_cost_calculator import AWSCostCalculator
```

### Khởi tạo

```python
# Singapore region
calculator = AWSCostCalculator(region="ap-southeast-1")

# US East region
calculator = AWSCostCalculator(region="us-east-1")
```

### Thêm EC2

```python
# Basic
calculator.add_ec2_instance("t3.medium", count=1)

# Đầy đủ
calculator.add_ec2_instance(
    instance_type="t3.medium",
    count=2,
    name="Web Server",
    hours_per_month=730  # Full month
)

# Part-time instance (12 giờ/ngày = 360 giờ/tháng)
calculator.add_ec2_instance(
    instance_type="t3.large",
    count=1,
    name="Dev Server",
    hours_per_month=360
)
```

### Thêm RDS

```python
# Basic
calculator.add_rds_instance("db.t3.small")

# Đầy đủ với Multi-AZ
calculator.add_rds_instance(
    instance_type="db.t3.medium",
    engine="PostgreSQL",
    storage_gb=200,
    multi_az=True,
    name="Production DB"
)
```

### Thêm S3

```python
calculator.add_s3_storage(storage_gb=500, name="Media")
```

### Thêm EBS

```python
calculator.add_ebs_volume(
    size_gb=100,
    volume_type="gp3",
    count=3,
    name="Data Volumes"
)
```

### Thêm Lambda

```python
calculator.add_lambda(
    requests_per_month=5_000_000,
    avg_duration_ms=200,
    memory_mb=256,
    name="API Function"
)
```

### Thêm Data Transfer

```python
calculator.add_data_transfer(
    gb_out_to_internet=1000,
    name="CDN Traffic"
)
```

### Xem kết quả

```python
# Tổng chi phí
total = calculator.get_total_cost()
print(f"Total: ${total:.2f}/month")

# In báo cáo đầy đủ
calculator.print_summary(project_name="My Project")

# Export JSON
calculator.export_to_json("report.json", project_name="My Project")

# Lấy data dictionary
report = calculator.generate_report(project_name="My Project")
print(report)
```

## Tips & Tricks

### 1. Tính chi phí cho môi trường Dev/Test/Prod

Tạo 3 files riêng:

```bash
# dev.json - Môi trường dev (rẻ)
# test.json - Môi trường test (trung bình)
# prod.json - Môi trường production (đầy đủ)

# So sánh
python3 compare_scenarios.py dev.json test.json prod.json
```

### 2. Tính chi phí theo giờ

```python
# Server chỉ chạy 8 giờ/ngày, 5 ngày/tuần
hours_per_month = 8 * 5 * 4  # = 160 giờ

calculator.add_ec2_instance(
    instance_type="t3.large",
    hours_per_month=hours_per_month
)
```

### 3. Reserved Instance simulation

```python
# On-demand
on_demand_cost = calculator.get_total_cost()

# Giả sử Reserved Instance giảm 40%
reserved_cost = on_demand_cost * 0.6

print(f"On-demand: ${on_demand_cost:.2f}")
print(f"Reserved: ${reserved_cost:.2f}")
print(f"Tiết kiệm: ${on_demand_cost - reserved_cost:.2f} (40%)")
```

### 4. Tạo báo cáo cho nhiều projects

```python
projects = [
    {"name": "Project A", "config": "project_a.json"},
    {"name": "Project B", "config": "project_b.json"},
]

for project in projects:
    calculator = load_config(project["config"])
    calculator.print_summary(project["name"])
```

## Automation Scripts

### Tự động tính và gửi email báo cáo

```python
from aws_cost_calculator import AWSCostCalculator
import json

def generate_monthly_report():
    calculator = AWSCostCalculator(region="ap-southeast-1")
    
    # Thêm services
    # ...
    
    report = calculator.generate_report("Monthly Report")
    
    # Lưu file
    with open(f"report_{datetime.now():%Y%m}.json", "w") as f:
        json.dump(report, f, indent=2)
    
    # Gửi email (implement your email logic)
    # send_email(report)

if __name__ == "__main__":
    generate_monthly_report()
```

### Cron job để tính định kỳ

```bash
# Thêm vào crontab
# Chạy mỗi đầu tháng
0 0 1 * * cd /path/to/calculator && python3 cli.py --config prod.json >> reports/$(date +\%Y\%m).log
```

## Troubleshooting

### Instance type không tồn tại

**Lỗi:** Instance type trả về $0.00

**Giải pháp:** Kiểm tra:
- Tên instance type đúng (vd: "t3.medium" không phải "t3medium")
- Instance type có trong region đã chọn
- Xem list instance types được hỗ trợ trong README.md

### File JSON lỗi

**Lỗi:** JSON decode error

**Giải pháp:**
- Kiểm tra syntax JSON (trailing commas, quotes)
- Validate tại https://jsonlint.com/
- Sử dụng template.json làm base

### Chi phí khác với AWS Calculator

**Giải pháp:**
- Tool này là ước tính
- Không tính Reserved Instance discounts
- Không tính một số phí phụ (CloudWatch, Load Balancer, etc.)
- Luôn verify với AWS Pricing Calculator chính thức

## Advanced Usage

### Tính chi phí cho nhiều regions cùng lúc

```python
regions = ["us-east-1", "ap-southeast-1"]

for region in regions:
    calc = AWSCostCalculator(region=region)
    calc.add_ec2_instance("t3.medium", count=2)
    print(f"{region}: ${calc.get_total_cost():.2f}/month")
```

### Custom pricing

```python
# Nếu bạn có custom pricing (enterprise discount, etc.)
calculator = AWSCostCalculator(region="us-east-1")
calculator.pricing.ec2_pricing["us-east-1"]["t3.medium"] *= 0.7  # 30% discount

# Tiếp tục tính toán
calculator.add_ec2_instance("t3.medium")
```

## Best Practices

1. ✅ Luôn backup file config
2. ✅ Sử dụng git để version control các configs
3. ✅ Tạo configs riêng cho dev/test/prod
4. ✅ Review và update configs định kỳ
5. ✅ So sánh với actual AWS bills
6. ✅ Document các assumptions trong config

## Resources

- [AWS Pricing Calculator](https://calculator.aws/)
- [AWS Pricing Documentation](https://aws.amazon.com/pricing/)
- [AWS Cost Management](https://aws.amazon.com/aws-cost-management/)
