# he-thong-cc

Bộ phiếu tư vấn của Trung tâm Ngoại ngữ MTEC và mã nguồn để tạo phiếu. Phiếu trong kho là mẫu trống, không có dữ liệu học viên.

**Kho này công khai.** Không đưa lên đây dữ liệu học viên, mật khẩu hoặc tài liệu nội bộ.

## Phiếu

Thư mục `phieu/`, khổ A4, điền được trên máy tính. Đây là bản nháp, chờ duyệt trước khi dùng.

| Phiếu | KIDS | TEENS | IELTS | Ai giữ |
|---|---|---|---|---|
| 1. Nhu cầu tư vấn | KIDS_1 | TEENS_1 | IELTS_1 | Trung tâm |
| 2. Đăng ký và đánh giá | KIDS_2 | TEENS_2A (Flyers), TEENS_2B (Jade, Sapphire, Advanced) | IELTS_2 | Trung tâm |
| 3. Phiếu thông báo | KIDS_3 | TEENS_3 | IELTS_3 | Phụ huynh |

## Tạo lại phiếu

Cần Python 3, Node.js, Playwright với Chromium và font Liberation Sans.

```bash
cd cong-cu/tao-phieu
pip install -r requirements.txt
npm install
npm run build
```

Phiếu mới nằm ở `cong-cu/tao-phieu/n/`, tên bắt đầu bằng `out_`. File `thu_` là bản điền thử để kiểm tra.

- `gen.py`, `gen2.py`: nội dung và bố cục phiếu
- `data.py`, `common.py`: khóa học, học phí, địa chỉ, số điện thoại
- `html2.js`: chuyển sang PDF
- `fill2.js`, `vnfont.js`: thêm ô điền, tự cộng điểm
