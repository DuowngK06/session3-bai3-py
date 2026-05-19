print("--- HỆ THỐNG QUẢN LÝ HỒ SƠ NHÂN VIÊN ---")

for i in range(1, 4):
    print("=== NHẬP THÔNG TIN NHÂN VIÊN THỨ", i, "/3 ===")
    
    
    nhap_dung = False
    
    while nhap_dung == False:
        ma_nv = input("1. Nhập Mã nhân viên: ")
        ten_nv = input("2. Nhập Họ và tên nhân viên: ")
        phong_ban = input("3. Nhập Phòng ban công tác: ")
        
      
        if ma_nv == "" or ten_nv == "":
            print("[LỖI] CẢNH BÁO: Mã nhân viên và Họ tên không được để trống!")
            print("Vui lòng nhập lại cho nhân viên này...\n")
        else:
            
            if phong_ban == "":
                phong_ban = "Chưa xếp phòng ban"
            nhap_dung = True
            
   
    print("\n========================================")
    print("       PHIẾU HỒ SƠ ĐIỆN TỬ       ")
    print("========================================")
    print(f" * Mã nhân viên :", {ma_nv})
    print(f" * Họ và tên    :", {ten_nv})
    print(f" * Phòng ban    :", {phong_ban})
    print("========================================")
    print(" Lưu hồ sơ thành công.\n")

print("Đã hoàn tất quá trình nhập cho 3 nhân viên!")