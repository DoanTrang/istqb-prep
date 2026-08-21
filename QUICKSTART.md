# AWS Cost Calculator - Hướng Dẫn Nhanh

## Bắt đầu trong 5 phút

### Bước 1: Chạy ví dụ mẫu

```bash
python3 aws_cost_calculator.py
```

Bạn sẽ thấy báo cáo chi phí cho một ứng dụng web mẫu.

### Bước 2: Thử chế độ Interactive

```bash
python3 cli.py --interactive
```

Trả lời các câu hỏi để tính toán chi phí cho dự án của bạn.

### Bước 3: Tạo file config cho dự án

Tạo file `my_project.json`:

```json
{
  "project_name": "Dự án của tôi",
  "region": "ap-southeast-1",
  "output_file": "my_estimate.json",
  
  "ec2_instances": [
    {
      "instance_type": "t3.medium",
      "count": 1,
      "name": "Web Server"
    }
  ],
  
  "rds_instances": [
    {
      "instance_type": "db.t3.small",
      "engine": "MySQL",
      "storage_gb": 50,
      "multi_az": false,
      "name": "Database"
    }
  ],
  
  "s3_buckets": [
    {
      "storage_gb": 100,
      "name": "Files"
    }
  ]
}
```

Chạy:
```bash
python3 cli.py --config my_project.json
```

## Các Ví dụ Sẵn có

### 1. Startup MVP (~$50-100/tháng)
```bash
python3 cli.py --config examples/startup_mvp.json
```

**Phù hợp cho:**
- MVP/prototype
- Dự án cá nhân
- Traffic thấp (<1000 users/day)

**Bao gồm:**
- 1 EC2 t3.small
- 1 RDS db.t3.micro
- 50GB S3
- Lambda cho API

### 2. E-commerce (~$400-500/tháng)
```bash
python3 cli.py --config examples/ecommerce_project.json
```

**Phù hợp cho:**
- Website thương mại điện tử
- Startup đã có traction
- Traffic trung bình (5000-10000 users/day)

**Bao gồm:**
- 3 EC2 instances (load balanced)
- RDS Multi-AZ
- 600GB S3
- Lambda functions
- CDN traffic

### 3. Enterprise App (~$5000+/tháng)
```bash
python3 cli.py --config examples/enterprise_app.json
```

**Phù hợp cho:**
- Ứng dụng enterprise
- High availability
- Traffic cao (50000+ users/day)

**Bao gồm:**
- 9 EC2 instances multi-tier
- 2 RDS Multi-AZ databases
- 8TB S3 storage
- Nhiều Lambda functions
- High data transfer

## So sánh Chi phí theo Region

### Singapore (ap-southeast-1) vs US East (us-east-1)

Chạy cùng một config với 2 regions:

```bash
# Singapore
python3 cli.py --config examples/startup_mvp.json

# Sửa region thành "us-east-1" trong file
# Chạy lại để so sánh
```

**Lưu ý:** Singapore thường đắt hơn US East khoảng 10-15%

## Tips Tiết kiệm Chi phí

### 1. Chọn Instance Type phù hợp
- ✅ Dùng T3 cho workload burstable (web servers)
- ✅ Dùng M5 cho general purpose cân bằng
- ✅ Dùng C5 cho compute-intensive (data processing)
- ✅ Dùng R5 cho memory-intensive (cache, databases)

### 2. Reserved Instances
- 💰 Tiết kiệm đến 72% cho commitment 1-3 năm
- 💰 Phù hợp cho production workload ổn định

### 3. Savings Plans
- 💰 Tiết kiệm 40-60% với flexibility cao hơn Reserved Instances
- 💰 Apply cho EC2, Lambda, Fargate

### 4. Spot Instances
- 💰 Tiết kiệm đến 90% cho non-critical workload
- ⚠️ Có thể bị terminate bất cứ lúc nào

### 5. Right-sizing
- 📊 Monitor usage và downsize khi cần
- 📊 Sử dụng AWS Compute Optimizer

### 6. S3 Storage Classes
- 🗄️ S3 Standard: Frequently accessed
- 🗄️ S3 IA (Infrequent Access): Save 40-50%
- 🗄️ S3 Glacier: Archive, save 80-90%

### 7. Auto Scaling
- ⚙️ Scale down khi không cần (off-hours, weekends)
- ⚙️ Save 30-50% cho dev/test environments

## Kịch bản Thực tế

### Kịch bản 1: Startup Bootstrap Budget

**Mục tiêu:** Chi phí thấp nhất có thể

```json
{
  "project_name": "Bootstrap Startup",
  "region": "us-east-1",
  
  "ec2_instances": [
    {
      "instance_type": "t3.micro",
      "count": 1,
      "name": "All-in-one Server"
    }
  ],
  
  "rds_instances": [],
  
  "s3_buckets": [
    {
      "storage_gb": 10,
      "name": "Essential Storage"
    }
  ]
}
```

**Chi phí dự tính:** ~$10-15/tháng

**Lưu ý:** Có thể dùng RDS Free Tier (12 tháng đầu)

### Kịch bản 2: Scalable Production App

**Mục tiêu:** Cân bằng giữa cost và reliability

```json
{
  "project_name": "Production App",
  "region": "ap-southeast-1",
  
  "ec2_instances": [
    {
      "instance_type": "t3.small",
      "count": 2,
      "name": "Web Servers"
    }
  ],
  
  "rds_instances": [
    {
      "instance_type": "db.t3.small",
      "engine": "PostgreSQL",
      "storage_gb": 100,
      "multi_az": true,
      "name": "Database"
    }
  ],
  
  "s3_buckets": [
    {
      "storage_gb": 200,
      "name": "Assets"
    }
  ],
  
  "lambda_functions": [
    {
      "requests_per_month": 1000000,
      "avg_duration_ms": 200,
      "memory_mb": 256,
      "name": "API"
    }
  ]
}
```

**Chi phí dự tính:** ~$150-200/tháng

### Kịch bản 3: High Traffic Application

**Mục tiêu:** Performance và availability

```json
{
  "project_name": "High Traffic App",
  "region": "ap-southeast-1",
  
  "ec2_instances": [
    {
      "instance_type": "m5.large",
      "count": 3,
      "name": "Web Tier"
    },
    {
      "instance_type": "c5.xlarge",
      "count": 2,
      "name": "API Tier"
    }
  ],
  
  "rds_instances": [
    {
      "instance_type": "db.r5.large",
      "engine": "PostgreSQL",
      "storage_gb": 500,
      "multi_az": true,
      "name": "Primary DB"
    }
  ]
}
```

**Chi phí dự tính:** ~$1500-2000/tháng

## Checklist Trước Khi Deploy

### Planning
- [ ] Đã estimate chi phí cho dự án
- [ ] Đã so sánh giữa các regions
- [ ] Đã xem xét Reserved Instances/Savings Plans
- [ ] Đã set budget alert

### Architecture
- [ ] Đã chọn instance types phù hợp
- [ ] Đã thiết kế Multi-AZ cho production
- [ ] Đã plan cho auto-scaling
- [ ] Đã xem xét serverless options (Lambda)

### Cost Optimization
- [ ] Đã enable CloudWatch monitoring
- [ ] Đã setup billing alerts
- [ ] Đã plan backup strategy
- [ ] Đã xem xét S3 lifecycle policies

### Security & Compliance
- [ ] Đã plan cho security groups
- [ ] Đã xem xét encryption costs (KMS)
- [ ] Đã plan cho compliance requirements

## Tools Bổ sung

### AWS Cost Explorer
- View actual costs
- Forecast future costs
- Analyze spending patterns

### AWS Budgets
- Set custom cost budgets
- Get alerts when exceeded
- Track Reserved Instance utilization

### AWS Trusted Advisor
- Cost optimization recommendations
- Performance improvements
- Security best practices

## Câu hỏi Thường gặp

**Q: Giá trong tool này có chính xác 100%?**
A: Không, đây là ước tính. Giá thực tế có thể khác do: discounts, support plans, data transfer thực tế, và các service khác không được tính.

**Q: Làm sao để giảm chi phí?**
A: Xem phần "Tips Tiết kiệm Chi phí" ở trên. Quan trọng nhất: right-sizing, Reserved Instances, và monitoring usage.

**Q: Region nào rẻ nhất?**
A: Thường US East (N. Virginia) là rẻ nhất. Singapore đắt hơn khoảng 10-15%.

**Q: Multi-AZ có đáng không?**
A: Với production database: CÓ. Chi phí tăng gấp đôi nhưng có high availability và auto-failover.

**Q: Khi nào nên dùng Lambda thay vì EC2?**
A: Khi traffic thấp hoặc sporadic. Lambda rẻ hơn cho workload không constant.

## Liên hệ & Support

Nếu cần hỗ trợ, hãy tạo issue trên GitHub repository hoặc tham khảo:
- [AWS Pricing Calculator](https://calculator.aws/)
- [AWS Documentation](https://docs.aws.amazon.com/)
- [AWS Cost Management](https://aws.amazon.com/aws-cost-management/)
