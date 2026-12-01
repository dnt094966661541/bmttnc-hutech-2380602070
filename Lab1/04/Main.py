# Chương trình quản lý sinh viên

from QuanLySinhVien import QuanLySinhVien

qlsv = QuanLySinhVien()


def docSo(thongBao):
    # Đọc một số nguyên, nhập sai thì trả về None thay vì báo lỗi
    try:
        return int(input(thongBao))
    except ValueError:
        return None


while True:
    print("\nCHƯƠNG TRÌNH QUẢN LÝ SINH VIÊN")
    print("*************************MENU**************************")
    print("**  1. Thêm sinh viên.                               **")
    print("**  2. Cập nhật thông tin sinh viên bởi ID.          **")
    print("**  3. Xóa sinh viên bởi ID.                         **")
    print("**  4. Tìm kiếm sinh viên theo tên.                  **")
    print("**  5. Sắp xếp sinh viên theo điểm trung bình.       **")
    print("**  6. Sắp xếp sinh viên theo tên chuyên ngành.      **")
    print("**  7. Hiển thị danh sách sinh viên.                 **")
    print("**  0. Thoát                                         **")
    print("*******************************************************")

    key = docSo("Nhập tùy chọn: ")

    if key == 1:
        print("\n1. Thêm sinh viên.")
        qlsv.nhapSinhVien()
        print("\nThêm sinh viên thành công!")
    elif key == 2:
        if qlsv.soLuongSinhVien() > 0:
            print("\n2. Cập nhật thông tin sinh viên.")
            ID = docSo("\nNhập ID: ")
            if ID is None:
                print("\nID phải là một số nguyên!")
            else:
                qlsv.updateSinhVien(ID)
        else:
            print("\nDanh sách sinh viên trống!")
    elif key == 3:
        if qlsv.soLuongSinhVien() > 0:
            print("\n3. Xóa sinh viên.")
            ID = docSo("\nNhập ID: ")
            if ID is None:
                print("\nID phải là một số nguyên!")
            elif qlsv.deleteById(ID):
                print("\nSinh viên có id =", ID, "đã bị xóa.")
            else:
                print("\nSinh viên có id =", ID, "không tồn tại.")
        else:
            print("\nDanh sách sinh viên trống!")
    elif key == 4:
        if qlsv.soLuongSinhVien() > 0:
            print("\n4. Tìm kiếm sinh viên theo tên.")
            name = input("\nNhập tên để tìm kiếm: ")
            searchResult = qlsv.findByName(name)
            qlsv.showSinhVien(searchResult)
        else:
            print("\nDanh sách sinh viên trống!")
    elif key == 5:
        if qlsv.soLuongSinhVien() > 0:
            print("\n5. Sắp xếp sinh viên theo điểm trung bình (GPA).")
            qlsv.sortByDiemTB()
            qlsv.showSinhVien(qlsv.getListSinhVien())
        else:
            print("\nDanh sách sinh viên trống!")
    elif key == 6:
        if qlsv.soLuongSinhVien() > 0:
            print("\n6. Sắp xếp sinh viên theo tên chuyên ngành.")
            qlsv.sortByMajor()
            qlsv.showSinhVien(qlsv.getListSinhVien())
        else:
            print("\nDanh sách sinh viên trống!")
    elif key == 7:
        if qlsv.soLuongSinhVien() > 0:
            print("\n7. Hiển thị danh sách sinh viên.")
            qlsv.showSinhVien(qlsv.getListSinhVien())
        else:
            print("\nDanh sách sinh viên trống!")
    elif key == 0:
        print("\nBạn đã chọn thoát chương trình!")
        break
    else:
        print("\nKhông có chức năng này!")
        print("\nHãy chọn chức năng trong hộp menu.")