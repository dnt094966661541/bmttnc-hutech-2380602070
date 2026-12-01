# Bài tập mở rộng - Câu 02: Tính tổng các số có trong một chuỗi
# Ví dụ: "-100#^sdfkj8902w3ir021@swf-20"
#   -> Giá trị dương: 9046. Giá trị âm: -120.
import re

chuoi = input("Nhập chuỗi: ")

# Tìm tất cả dãy số, dấu '-' ngay trước dãy số được tính là số âm
cac_so = re.findall(r'-?\d+', chuoi)

tong_duong = 0   # tổng giá trị tuyệt đối của tất cả các số tìm được
tong_am = 0      # tổng các số có dấu '-' đứng trước
for s in cac_so:
    gia_tri = int(s)
    tong_duong += abs(gia_tri)
    if gia_tri < 0:
        tong_am += gia_tri

print("Giá trị dương:", tong_duong)
print("Giá trị âm:", tong_am)