# Câu 05: Tính tiền thực lĩnh (chuẩn 44 giờ/tuần, giờ làm thêm trả 150%)
so_gio_lam = float(input("Nhập số giờ làm mỗi tuần: "))
luong_gio = float(input("Nhập mức lương trên mỗi giờ làm tiêu chuẩn: "))
gio_tieu_chuan = 44
gio_vuot_chuan = max(0, so_gio_lam - gio_tieu_chuan)
gio_trong_chuan = min(so_gio_lam, gio_tieu_chuan)
thuc_linh = gio_trong_chuan * luong_gio + gio_vuot_chuan * luong_gio * 1.5
print(f"Số tiền thực lĩnh của nhân viên: {thuc_linh}")