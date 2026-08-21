# AWS Cost Calculator - Công cụ Tính Toán Chi Phí AWS

## Giới thiệu

AWS Cost Calculator là công cụ giúp bạn ước tính chi phí hàng tháng cho các dịch vụ AWS phổ biến trong dự án của bạn.

## Tính năng

✅ **Các dịch vụ được hỗ trợ:**
- EC2 (Elastic Compute Cloud) - Virtual servers
- RDS (Relational Database Service) - Managed databases
- S3 (Simple Storage Service) - Object storage
- Lambda - Serverless functions
- EBS (Elastic Block Store) - Block storage volumes
- Data Transfer - Network egress costs

✅ **Tính năng khác:**
- Hỗ trợ nhiều AWS regions (us-east-1, ap-southeast-1)
- Tính toán chi phí Multi-AZ cho RDS
- Tính toán chi phí theo giờ cho EC2
- Export báo cáo ra JSON
- CLI với chế độ interactive
- Sử dụng file config JSON

## Cài đặt

### Yêu cầu
- Python 3.7+
- Không cần thư viện bên ngoài (sử dụng Python standard library)

### Cách sử dụng

```bash
# Clone repository
git clone <repository-url>
cd workspace

# Cấp quyền thực thi
chmod +x aws_cost_calculator.py cli.py
```

## Hướng dẫn sử dụng

### 1. Chạy ví dụ mẫu

```bash
python3 aws_cost_calculator.py
```

Hoặc qua CLI:

```bash
python3 cli.py --example
```

### 2. Chế độ Interactive (Tương tác)

```bash
python3 cli.py --interactive
```

Chương trình sẽ hỏi từng thông tin:
- Tên dự án
- AWS Region
- Các dịch vụ cần sử dụng
- Cấu hình cho từng dịch vụ

### 3. Sử dụng File Config

Tạo file JSON với cấu hình dự án:

```bash
python3 cli.py --config examples/ecommerce_project.json
```

## Ví dụ Cấu hình JSON

### Ví dụ đơn giản

```json
{
  "project_name": "My Web App",
  "region": "ap-southeast-1",
  "output_file": "my_cost_estimate.json",
  
  "ec2_instances": [
    {
      "instance_type": "t3.medium",
      "count": 2,
      "name": "Web Servers"
    }
  ],
  
  "rds_instances": [
    {
      "instance_type": "db.t3.small",
      "engine": "MySQL",
      "storage_gb": 100,
      "multi_az": false,
      "name": "Database"
    }
  ],
  
  "s3_buckets": [
    {
      "storage_gb": 200,
      "name": "Static Assets"
    }
  ]
}
```

## Sử dụng trong Code Python

### Import và khởi tạo

```python
from aws_cost_calculator import AWSCostCalculator

# Tạo calculator cho region Singapore
calculator = AWSCostCalculator(region="ap-southeast-1")
```

### Thêm EC2 Instances

```python
# Thêm 2 web servers
calculator.add_ec2_instance(
    instance_type="t3.medium",
    count=2,
    name="Web Server"
)

# Thêm app server chạy 12 giờ/ngày (360 giờ/tháng)
calculator.add_ec2_instance(
    instance_type="t3.large",
    count=1,
    name="App Server",
    hours_per_month=360
)
```

### Thêm RDS Database

```python
# Thêm PostgreSQL database với Multi-AZ
calculator.add_rds_instance(
    instance_type="db.t3.medium",
    engine="PostgreSQL",
    storage_gb=200,
    multi_az=True,
    name="Production DB"
)
```

### Thêm S3 Storage

```python
# Thêm 500 GB S3 storage
calculator.add_s3_storage(
    storage_gb=500,
    name="Media Files"
)
```

### Thêm EBS Volumes

```python
# Thêm 3 volumes gp3 100GB mỗi cái
calculator.add_ebs_volume(
    size_gb=100,
    volume_type="gp3",
    count=3,
    name="App Storage"
)
```

### Thêm Lambda Functions

```python
# Lambda với 5 triệu requests/tháng
calculator.add_lambda(
    requests_per_month=5_000_000,
    avg_duration_ms=200,
    memory_mb=256,
    name="API Handler"
)
```

### Thêm Data Transfer

```python
# 1TB data transfer ra Internet
calculator.add_data_transfer(
    gb_out_to_internet=1000,
    name="CDN Traffic"
)
```

### Xem báo cáo và export

```python
# In ra màn hình
calculator.print_summary(project_name="My Project")

# Export ra JSON
calculator.export_to_json("cost_report.json", project_name="My Project")

# Lấy tổng chi phí
total = calculator.get_total_cost()
print(f"Tổng chi phí: ${total:.2f}/tháng")
```

## Các Instance Types được hỗ trợ

### EC2 Instance Types

**T3 (Burstable General Purpose):**
- t3.micro - 2 vCPU, 1GB RAM
- t3.small - 2 vCPU, 2GB RAM
- t3.medium - 2 vCPU, 4GB RAM
- t3.large - 2 vCPU, 8GB RAM
- t3.xlarge - 4 vCPU, 16GB RAM
- t3.2xlarge - 8 vCPU, 32GB RAM

**M5 (General Purpose):**
- m5.large - 2 vCPU, 8GB RAM
- m5.xlarge - 4 vCPU, 16GB RAM
- m5.2xlarge - 8 vCPU, 32GB RAM
- m5.4xlarge - 16 vCPU, 64GB RAM

**C5 (Compute Optimized):**
- c5.large - 2 vCPU, 4GB RAM
- c5.xlarge - 4 vCPU, 8GB RAM
- c5.2xlarge - 8 vCPU, 16GB RAM

**R5 (Memory Optimized):**
- r5.large - 2 vCPU, 16GB RAM
- r5.xlarge - 4 vCPU, 32GB RAM
- r5.2xlarge - 8 vCPU, 64GB RAM

### RDS Instance Types

- db.t3.micro, db.t3.small, db.t3.medium, db.t3.large
- db.m5.large, db.m5.xlarge, db.m5.2xlarge
- db.r5.large, db.r5.xlarge

### EBS Volume Types

- **gp3** - General Purpose SSD (Recommended)
- **gp2** - General Purpose SSD (Previous generation)
- **io2** - Provisioned IOPS SSD (High performance)

## AWS Regions được hỗ trợ

- **us-east-1** - US East (N. Virginia)
- **ap-southeast-1** - Asia Pacific (Singapore)

## Ví dụ Output

```
======================================================================
BÁO CÁO CHI PHÍ AWS - My Web Application
======================================================================
Region: ap-southeast-1
Ngày tạo: 2026-08-21T07:41:00.000000
----------------------------------------------------------------------

RDS - Production DB
  Chi phí: $166.32/tháng (35.2%)
  Chi tiết: {
    "instance_type": "db.t3.medium",
    "engine": "PostgreSQL",
    "storage_gb": 200,
    "multi_az": true,
    ...
  }

EC2 - Web Server
  Chi phí: $67.77/tháng (14.3%)
  ...

======================================================================
TỔNG CHI PHÍ: $472.50/tháng
DỰ TÍNH NĂM: $5,670.00/năm
======================================================================
```

## Lưu ý quan trọng

### Giá cả
- ⚠️ Giá trong tool này là **ước tính** dựa trên giá công khai của AWS
- ⚠️ Giá có thể thay đổi theo thời gian
- ⚠️ Một số chi phí khác có thể phát sinh:
  - CloudWatch monitoring
  - Elastic Load Balancer
  - NAT Gateway
  - VPC endpoints
  - Snapshot backups
  - Reserved Instance discounts không được tính
  - Savings Plans không được tính

### Khuyến nghị
- ✅ Luôn kiểm tra giá chính thức tại [AWS Pricing Calculator](https://calculator.aws/)
- ✅ Xem xét Reserved Instances hoặc Savings Plans để tiết kiệm chi phí
- ✅ Bật Cost Explorer và set up billing alerts
- ✅ Sử dụng AWS Cost Anomaly Detection

## Các File Ví dụ

Trong thư mục `examples/`:

1. **startup_mvp.json** - Dự án startup nhỏ (~$50-100/tháng)
2. **ecommerce_project.json** - Website thương mại điện tử trung bình (~$400-500/tháng)
3. **enterprise_app.json** - Ứng dụng enterprise lớn (~$5000+/tháng)

Chạy ví dụ:
```bash
python3 cli.py --config examples/startup_mvp.json
python3 cli.py --config examples/ecommerce_project.json
python3 cli.py --config examples/enterprise_app.json
```

## Mở rộng

### Thêm Region mới

Sửa file `aws_cost_calculator.py`, thêm giá cho region mới trong class `AWSPricing`:

```python
self.ec2_pricing = {
    "us-east-1": { ... },
    "ap-southeast-1": { ... },
    "eu-west-1": {  # Region mới
        "t3.micro": 0.0114 * 730,
        # ... thêm các instance types
    }
}
```

### Thêm Instance Type mới

Thêm giá instance type mới vào các dictionary trong `AWSPricing`.

### Thêm Service mới

Tạo method mới trong class `AWSCostCalculator`:

```python
def add_new_service(self, param1, param2, ...):
    """Thêm service mới"""
    monthly_cost = # tính toán
    
    service = ServiceCost(
        service_name=f"Service Name",
        monthly_cost=monthly_cost,
        details={...},
        region=self.region
    )
    self.services.append(service)
    return service
```

## Troubleshooting

### Lỗi "Instance type not found"
- Kiểm tra tên instance type đúng format (vd: t3.medium, db.t3.small)
- Đảm bảo instance type được hỗ trợ trong region đã chọn

### Lỗi JSON
- Kiểm tra syntax JSON đúng format
- Sử dụng [JSONLint](https://jsonlint.com/) để validate

## License

MIT License - Tự do sử dụng cho mục đích cá nhân và thương mại

## Tác giả

AWS Cost Calculator Tool

## Đóng góp

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

Nếu có câu hỏi hoặc issues, vui lòng tạo issue trên GitHub repository.
