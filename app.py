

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
    pass


def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    tong_tien = 0

    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                tong_tien += item["gia"] * so_luong

    tien_phai_tra = tong_tien + P
def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1

    tong_tien = 0

    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                tong_tien += item["gia"] * so_luong

    tien_phai_tra = tong_tien + PHI_DONG_GOI

    if tien_khach_dua < tien_phai_tra:
        return -1

    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                item["con_lai"] -= so_luong

    tien_thua = tien_khach_dua - tien_phai_tra

    gio_hang.clear()

    return tien_thua



if __name__ == "__main__":
    print("Đặt món căng tin")
