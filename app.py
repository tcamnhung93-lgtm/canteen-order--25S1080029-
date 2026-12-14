PHI_DONG_GOI = 10000    # 1000*(9+1)  MSSV: 25S10800029 

mon = [
 {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
 {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
 {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]
gio_hang = {} # mã món -> số lượng trong giỏ
def them_vao_gio(ma_mon, so_luong):
    mon_found = None
    for item in mon:
        if item["ma"] == ma_mon:
            mon_found = item
            break
    
    if mon_found is None:
        return False
    
    so_luong_hien_tai = gio_hang.get(ma_mon, 0)
    so_luong_moi = so_luong_hien_tai + so_luong
    
    if so_luong_moi > mon_found["con_lai"] or so_luong <= 0:
        return False
        
    gio_hang[ma_mon] = so_luong_moi
    return True
def xem_gio_hang():
    if not gio_hang:
        return 0
    
    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        mon_found = None
        for item in mon:
            if item["ma"] == ma_mon:
                mon_found = item
                break
        if mon_found:
            thanh_tien = so_luong * mon_found["gia"]
            print(f"{mon_found['ten']} - Số lượng: {so_luong} - Thành tiền: {thanh_tien}đ")
            tong_tien += thanh_tien
            
    return tong_tien
def thanh_toan(tien_khach_dua):
 pass
if __name__ == "__main__":
 print("Đặt món căng tin")