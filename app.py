

PHI_DONG_GOI = 7000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ

def them_vao_gio(ma_mon, so_luong):
    pass


def xem_gio_hang():
    tong_tien = 0

    if not gio_hang:
        print("Giỏ hàng trống!")
        return 0

    print("========== GIỎ HÀNG ==========")

    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                thanh_tien = item["gia"] * so_luong

                print("Tên món:", item["ten"])
                print("Số lượng:", so_luong)
                print("Thành tiền:", f"{thanh_tien:,} VND")

                tong_tien += thanh_tien

    print("------------------------------")
    print("Tổng tiền:", f"{tong_tien:,} VND")

    return tong_tien


def thanh_toan(tien_khach_dua):
    pass

if __name__ == "__main__":
    print("Đặt món căng tin")
