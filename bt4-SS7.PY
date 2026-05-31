import sys

# --- BẪY 1: Kiểm tra số lượng phiếu đăng ký ---
try:
    num_forms = int(input("Nhập số lượng phiếu đăng ký cần xử lý: "))
    if num_forms <= 0:
        print("Số lượng phiếu đăng ký không hợp lệ")
        sys.exit() # Kết thúc chương trình
except ValueError:
    print("Số lượng phiếu đăng ký không hợp lệ")
    sys.exit()

# Vòng lặp xử lý từng phiếu
for i in range(num_forms):
    print(f"\n--- Nhập dữ liệu cho phiếu thứ {i+1} ---")
    raw_data = input("Chuỗi đăng ký: ")
    
    # --- BẪY 2: Kiểm tra số lượng phần dữ liệu ---
    parts = raw_data.split('|')
    if len(parts) != 4:
        print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
        continue # Bỏ qua và chuyển sang phiếu tiếp theo
        
    # Làm sạch khoảng trắng cơ bản cho từng phần
    raw_name = parts[0].strip()
    raw_course = parts[1].strip()
    raw_id = parts[2].strip()
    raw_email = parts[3].strip()
    
    # --- BẪY 4: Kiểm tra Mã học viên ---
    student_id = raw_id.upper()
    if len(student_id) < 4:
        print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
        continue
        
    # --- BẪY 3: Kiểm tra Email ---
    email = raw_email.lower()
    if '@' not in email:
        print("Email không hợp lệ. Bỏ qua phiếu này")
        continue
        
    # --- CHUẨN HÓA CÁC TRƯỜNG CÒN LẠI ---
    # Dùng split() và join() để loại bỏ hoàn toàn các khoảng trắng kép ở giữa (nếu có)
    student_name = " ".join(raw_name.split()).title()
    course_name = " ".join(raw_course.split()).title()
    
    # --- TẠO MÃ XÁC NHẬN ---
    # Tên khóa học: Viết hoa toàn bộ và thay thế khoảng trắng bằng gạch ngang
    course_code = "-".join(raw_course.split()).upper()
    confirmation_code = f"{student_id}_{course_code}"
    
    # --- IN KẾT QUẢ ĐÃ CHUẨN HÓA ---
    print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
    print(f"Học viên: {student_name}")
    print(f"Khóa học: {course_name}")
    print(f"Mã học viên: {student_id}")
    print(f"Email: {email}")
    print(f"Mã xác nhận: {confirmation_code}")
