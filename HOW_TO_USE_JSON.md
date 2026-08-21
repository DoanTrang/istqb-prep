# Hướng dẫn sử dụng file JSON tính chi phí AWS

## 📄 File JSON của bạn

**Đường dẫn:** `/workspace/my_project_cost.json`

**Tên file:** `my_project_cost.json`

---

## 🚀 Cách sử dụng

### 1. Tính chi phí với file này:

```bash
cd /workspace
python3 cli.py --config my_project_cost.json
```

### 2. Kết quả hiện tại:

```
TỔNG CHI PHÍ: $231.20/tháng
DỰ TÍNH NĂM: $2,774.40/năm
```

**Chi tiết phân bổ:**
- EC2 Web Servers (2x t3.medium): $67.74/tháng (29.3%)
- RDS Database Multi-AZ: $66.98/tháng (29.0%)
- Data Transfer (500GB): $45.00/tháng (19.5%)
- EBS Volumes: $21.12/tháng (9.1%)
- EC2 Admin Server: $16.94/tháng (7.3%)
- S3 Storage: $8.75/tháng (3.7%)
- Lambda Functions: $4.66/tháng (2.0%)

---

## ✏️ Cách chỉnh sửa file JSON

### Thay đổi số lượng EC2 instances:

```json
"ec2_instances": [
  {
    "instance_type": "t3.medium",
    "count": 3,  // Thay đổi từ 2 thành 3
    "name": "Web Server"
  }
]
```

### Thay đổi loại instance:

```json
"instance_type": "t3.large",  // Nâng cấp từ t3.medium
```

### Thay đổi region:

```json
"region": "us-east-1"  // Đổi từ Singapore sang US (rẻ hơn ~10%)
```

### Bật/Tắt Multi-AZ cho RDS:

```json
"multi_az": false  // Đổi thành false để giảm 50% chi phí RDS
```

### Thêm storage S3:

```json
"s3_buckets": [
  {
    "storage_gb": 1000,  // Tăng từ 300GB
    "name": "Product Images"
  }
]
```

---

## 🎯 Các loại instance có sẵn

### EC2 Instances

**Giá rẻ - Cho dev/test:**
- `t3.micro` - 2 vCPU, 1GB RAM
- `t3.small` - 2 vCPU, 2GB RAM
- `t3.medium` - 2 vCPU, 4GB RAM

**Trung bình - Cho production:**
- `t3.large` - 2 vCPU, 8GB RAM
- `m5.large` - 2 vCPU, 8GB RAM
- `m5.xlarge` - 4 vCPU, 16GB RAM

**Cao cấp - High performance:**
- `c5.xlarge` - 4 vCPU, 8GB RAM (Compute optimized)
- `r5.large` - 2 vCPU, 16GB RAM (Memory optimized)

### RDS Instances

- `db.t3.micro` - Nhỏ nhất (~$14/tháng)
- `db.t3.small` - Startup/SMB (~$34/tháng)
- `db.t3.medium` - Production (~$68/tháng)
- `db.t3.large` - High traffic (~$136/tháng)
- `db.m5.large` - Enterprise (~$171/tháng)

### EBS Volume Types

- `gp3` - General Purpose SSD (Khuyên dùng, rẻ nhất)
- `gp2` - General Purpose SSD (Cũ hơn)
- `io2` - High Performance (Đắt nhất, cho database)

---

## 💡 Tips tiết kiệm chi phí

### 1. Giảm 50% chi phí RDS:
Nếu không cần high availability, tắt Multi-AZ:
```json
"multi_az": false
```
**Tiết kiệm:** ~$28/tháng

### 2. Downsize EC2 instances:
Đổi từ `t3.medium` → `t3.small`:
```json
"instance_type": "t3.small",
"count": 2
```
**Tiết kiệm:** ~$34/tháng

### 3. Chuyển sang US region:
```json
"region": "us-east-1"
```
**Tiết kiệm:** ~10-15% tổng chi phí (~$25/tháng)

### 4. Giảm data transfer:
Sử dụng CloudFront CDN để cache static content
```json
"gb_out_to_internet": 200  // Giảm từ 500GB
```
**Tiết kiệm:** ~$27/tháng

### 5. Dùng Reserved Instances:
Commit 1-3 năm để giảm 40-70% chi phí EC2 và RDS
**Tiết kiệm:** ~$80-100/tháng

---

## 📊 So sánh với các scenarios khác

```bash
# So sánh với startup MVP
python3 compare_scenarios.py my_project_cost.json examples/startup_mvp.json

# So sánh chi phí giữa Singapore và US
python3 compare_scenarios.py --regions my_project_cost.json
```

---

## 🎨 Tạo scenarios mới

### Scenario 1: Chi phí tối thiểu (Dev Environment)
```bash
cp my_project_cost.json dev_environment.json
# Sửa: 
# - count: 1 cho mọi instance
# - instance types: t3.micro hoặc t3.small
# - multi_az: false
# - Giảm storage
```

### Scenario 2: High Traffic (Scale lên)
```bash
cp my_project_cost.json high_traffic.json
# Sửa:
# - count: 4-6 cho web servers
# - instance types: m5.large hoặc m5.xlarge
# - RDS: db.m5.large
# - Tăng data transfer: 2000-5000GB
```

---

## 🔗 Files liên quan

- **File config của bạn:** `/workspace/my_project_cost.json`
- **Báo cáo output:** `/workspace/website_cost_report.json`
- **Các ví dụ khác:** `/workspace/examples/`

---

## 📞 Cần trợ giúp?

Xem tài liệu:
- `README.md` - Hướng dẫn tổng quan
- `QUICKSTART.md` - Bắt đầu nhanh
- `USAGE.md` - Hướng dẫn chi tiết

Hoặc chạy:
```bash
python3 cli.py --help
```
