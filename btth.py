raw_input = "   nGuyen vaN aN  ;  2004   "
current_year = 2026

while True:
    print("===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice == '1':
        print("Chuỗi dữ liệu gốc hiện tại:")
        print(f"'{raw_input}'")
        
    elif choice == '2':
        parts = raw_input.split(';')
        
        full_name = parts[0].strip().title()
        
        birth_year = int(parts[1].strip())
        age = current_year - birth_year
        
        print("KẾT QUẢ CHUẨN HÓA DỮ LIỆU:")
        print(f"Họ và tên: {full_name}")
        print(f"Tuổi hiện tại: {age} tuổi")
        
    elif choice == '3':
        parts = raw_input.split(';')
        
        clean_name_string = parts[0].strip()
        name_words = clean_name_string.split()
        
        last_name = name_words[0]
        middle_name = name_words[1]
        first_name = name_words[2]
        
        clean_year_string = parts[1].strip()
        
        raw_email = last_name[0] + middle_name[0] + first_name
        email = f"{raw_email.lower()}@company.com"
        
        member_id = f"{first_name.upper()}{clean_year_string[-2:]}"
        full_name_formatted = clean_name_string.title()
        
        print("===============================")
        print("      THẺ THÀNH VIÊN MỚI       ")
        print("===============================")
        print(f"Họ và tên  : {full_name_formatted}")
        print(f"Mã ID      : {member_id}")
        print(f"Email      : {email}")
        print("===============================")
        
    elif choice == '4':
        print("Chương trình đã dừng!")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")