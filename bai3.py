du_lieu = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

lua_chon = ""

while True:

    lua_chon = input(
        "===== HỆ THỐNG QUẢN LÝ NHÂN SỰ ====="
        "\n1. Hiển thị chuỗi dữ liệu gốc"
        "\n2. Chuẩn hóa dữ liệu và in báo cáo"
        "\n3. Tìm kiếm nhân viên theo ID"
        "\n4. Thoát chương trình"
        "\n\nNhập lựa chọn của bạn : "
    )

    if lua_chon == "1":

        print()
        print(du_lieu)
        print()

    elif lua_chon == "2":

        print("\n--- CHUẨN HÓA DỮ LIỆU ---")

        ds_nv = du_lieu.split("|")

        for nv in ds_nv:

            tt = nv.split(";")

            ma_nv = tt[0].strip().upper()
            ten_nv = tt[1].strip().title()
            sdt = tt[2].strip().replace("-", "")
            phong = tt[3].strip().upper()

            if sdt.isdigit():
                hien_sdt = "******" + sdt[-4:]
            else:
                hien_sdt = "Invalid Format"

            print("Mã nhân viên :", ma_nv)
            print("Tên :", ten_nv)
            print("Phòng ban :", phong)
            print("SDT :", hien_sdt)
            print()

    elif lua_chon == "3":

        print("\n--- TÌM NHÂN VIÊN ---\n")

        ma_can_tim = input("Nhập ID cần tìm kiếm : ").strip().upper()

        tim_thay = False

        for nv in du_lieu.split("|"):

            tt = nv.split(";")

            ma_nv = tt[0].strip().upper()

            if ma_nv == ma_can_tim:

                ten_nv = tt[1].strip().title()
                phong = tt[3].strip().upper()
                sdt = tt[2].strip().replace("-", "")

                if sdt.isdigit():
                    hien_sdt = "******" + sdt[-4:]
                else:
                    hien_sdt = "Invalid Format"

                print("\nMã nhân viên :", ma_nv)
                print("Tên :", ten_nv)
                print("Phòng ban :", phong)
                print("SDT :", hien_sdt)
                print()

                tim_thay = True
                break

        if not tim_thay:
            print("Không tìm thấy nhân viên có id như vậy\n")

    elif lua_chon == "4":

        print("\n--- KẾT THÚC CHƯƠNG TRÌNH ---")
        break

    else:

        print("\nLựa chọn không hợp lệ ! Vui lòng nhập lại\n")