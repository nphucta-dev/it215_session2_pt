"""
1. Input của bài toán là gì?
Không có input từ client — không có path parameter, query parameter hay request body. Dữ liệu đầu vào là list books cố định trong server (có thể chứa dữ liệu bẫy: thiếu field, quantity âm).
2. Output mong muốn là gì?
json// Có sách sắp hết hàng
{
    "message": "Danh sách sách sắp hết hàng",
    "data": [ /* các sách có quantity hợp lệ và <= 5 */ ]
}

// Không có sách nào
{
    "message": "Không có sách nào sắp hết hàng",
    "data": []
}
3. Điều kiện xác định sách sắp hết hàng?
"quantity" tồn tại trong sách
AND quantity >= 0          (loại giá trị âm)
AND quantity <= 5          (ngưỡng sắp hết hàng)

Phần 2: Đề xuất giải pháp
Giải pháp 1 — Vòng lặp for truyền thống
pythonlow_stock = []
for book in books:
    if "quantity" not in book:
        continue
    if book["quantity"] < 0:
        continue
    if book["quantity"] <= 5:
        low_stock.append(book)
Giải pháp 2 — List comprehension
pythonlow_stock = [
    b for b in books
    if "quantity" in b and b["quantity"] >= 0 and b["quantity"] <= 5
]

Tiêu chí              | Vòng lặp for                              | List comprehension
----------------------|-------------------------------------------|------------------------------------------
Độ dễ hiểu            | Cao - mỗi điều kiện 1 dòng rõ ràng       | Trung bình - nhiều điều kiện dồn 1 dòng
Độ ngắn gọn           | Dài hơn                                   | Ngắn gọn hơn
Dễ xử lý bẫy dữ liệu | Dễ - continue tách biệt từng trường hợp  | Khó đọc khi nhiều điều kiện lồng nhau
Dễ bảo trì            | Cao - thêm/sửa điều kiện không ảnh hưởng | Trung bình - phải sửa cả chuỗi điều kiện

Phần 4: Thiết kế luồng xử lý
Khởi tạo FastAPI app
        ↓
Khai báo list books (gồm cả dữ liệu bẫy)
        ↓
Đăng ký endpoint GET /books/low-stock
        ↓
Duyệt từng book trong books
        ├── "quantity" không tồn tại → bỏ qua (continue)
        ├── quantity < 0             → bỏ qua (continue)
        └── quantity <= 5            → thêm vào low_stock
        ↓
        ├── low_stock rỗng → {"message": "Không có sách nào sắp hết hàng", "data": []}
        └── low_stock có data → {"message": "Danh sách sách sắp hết hàng", "data": low_stock}
"""

from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic",      "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner",  "quantity": 3},
    {"id": 3, "title": "Clean Code",        "quantity": 5},
    {"id": 4, "title": "Database Design",   "quantity": 0},
    {"id": 5, "title": "Web API Design",    "quantity": 20},
    {"id": 6, "title": "Java Basic"},                        # bẫy: thiếu quantity
    {"id": 7, "title": "Spring Boot",       "quantity": -2}, # bẫy: quantity âm
]

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock = []
    for book in books:
        if "quantity" not in book:   
            continue
        if book["quantity"] < 0:     
            continue
        if book["quantity"] <= 5:    
            low_stock.append(book)

    if not low_stock:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock
    }