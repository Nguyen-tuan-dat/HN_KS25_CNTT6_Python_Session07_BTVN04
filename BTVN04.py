# 1. Phân tích
# - Input: Số lượng phiếu cần xử lý (int). Chuỗi dữ liệu nhập vào cho từng phiếu (str)
# - Output: Phiếu đăng kí đã được định dạng chuẩn. Các thông báo lỗi tương ứng khi hệ thống phát hiện bẫy dữ liệu
# 2. Giải pháp
# - Sử dụng phương thức .isdigit() để kiểm tra chuỗi nhập vào có phải hoàn toàn là ký tự số hay không. 
# Nếu là số và có giá trị > 0, ta ép kiểu sang số nguyên int rồi dùng lệnh break để thoát vòng lặp và đi tiếp
# Nếu người dùng nhập chữ, số âm hoặc số 0, hệ thống sẽ thông báo yêu cầu nhập lại
# - Tách dữ liệu bằng .split('|')
# - Sử dụng hàm len() để kiểm tra danh sách sau khi tách
# - Họ tên học viên & Tên khóa học: kết hợp .strip() và .title()
# - Mã học viên .strip().upper()
# - Email .strip().lower()

# 3. Code hoàn chỉnh
while True:
    input_data = input("Nhập số lượng phiếu đăng ký cần xử lý: ").strip()
    if input_data.isdigit() and int(input_data) > 0:
        num_tickets = int(input_data)
        break  
    else:
        print("Số lượng phiếu đăng ký không hợp lệ. Vui lòng nhập lại!")
for i in range(1, num_tickets + 1):
    print(f"\n--- Nhập thông tin cho phiếu số {i} ---")
    raw_input = input("Định dạng (Họ tên | Khóa học | Mã học viên | Email): ")
    parts = raw_input.split('|')
    if len(parts) != 4:
        print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
        continue  
    student_name = parts[0].strip().title()
    course_name = parts[1].strip().title()
    student_id = parts[2].strip().upper()
    email = parts[3].strip().lower()
    if len(student_id) < 5:
        print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
        continue  
    if '@' not in email:
        print("Email không hợp lệ. Bỏ qua phiếu này")
        continue   
    course_format = course_name.upper().replace(" ", "-")
    confirm_code = f"{student_id}_{course_format}"
    
    print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
    print(f"Học viên:    {student_name}")
    print(f"Khóa học:    {course_name}")
    print(f"Mã học viên: {student_id}")
    print(f"Email:       {email}")
    print(f"Mã xác nhận: {confirm_code}")
    print("======================================")