# PHẦN 1: PHÂN TÍCH LỖI

# 1. Endpoint hiện tại có Path Parameter không?

# Có. Endpoint được khai báo là:

# @app.get("/orders/status/{status}")

# Trong đó, {status} là Path Parameter.

# 2. Path Parameter trong bài này là gì?

# Path Parameter là:

# status

# Nó dùng để nhận giá trị trạng thái đơn hàng trực tiếp từ URL.

# 3. Khi gọi /orders/status/pending, biến status nhận giá trị gì?

# Khi gọi:

# GET /orders/status/pending

# thì biến:

# status = "pending"

# Tương tự:

# GET /orders/status/paid

# -> status = "paid"

# GET /orders/status/cancelled

# -> status = "cancelled"

# 4. Vì sao API hiện tại trả về sai dữ liệu?

# Vì mặc dù đã nhận được giá trị status từ URL, nhưng chương trình không sử dụng biến này để lọc danh sách đơn hàng.

# API luôn trả về toàn bộ danh sách orders nên kết quả chứa cả các đơn hàng có trạng thái pending, paid và cancelled.

# 5. Dòng code nào đang khiến API bỏ qua giá trị status?

# Dòng:

# return orders

# Dòng này trả về toàn bộ danh sách đơn hàng mà không kiểm tra hay lọc theo giá trị của biến status, nên Path Parameter không được sử dụng trong logic xử lý.