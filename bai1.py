# (1) Phân tích lỗi
# Tuple product_info ban đầu có bao nhiêu phần tử?
# Có 4 phần tử: "SP001", "Áo polo nam", "Size L", 299000
# Phần tử "SP001" đang nằm ở index nào?
# Index 0 (vì tuple đánh chỉ số từ 0)
# Vì sao dòng sau lấy sai mã sản phẩm?
# product_code = product_info[1]
# Vì index 1 trỏ đến phần tử thứ hai là "Áo polo nam", không phải mã sản phẩm
# Phần tử "Áo polo nam" đang nằm ở index nào?
# Index 1
# Vì sao dòng sau lấy sai tên sản phẩm?
# product_name = product_info[2]
# Vì index 2 trỏ đến phần tử thứ ba là "Size L", không phải tên sản phẩm
# Vì sao dòng sau gây lỗi?
# product_length = product_info.length()
# Tuple trong Python không có phương thức .length(); lỗi AttributeError
# Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
# Dùng hàm len(product_info)
# Vì sao dòng sau không hợp lệ?
# product_info[3] = 279000
# Tuple là immutable (không thể thay đổi), không cho phép gán giá trị mới cho phần tử
# Tuple có cho phép sửa trực tiếp phần tử không?
# Không. Tuple là kiểu dữ liệu bất biến.
# Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
# Tạo tuple mới bằng cách ghép các phần tử cũ với giá mới, ví dụ:
# product_info_new = (product_info[0], product_info[1], product_info[2], 279000)
# (2) sửa lỗi
product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)
product_info_updated = (product_info[0], product_info[1], product_info[2], 279000)
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info_updated)