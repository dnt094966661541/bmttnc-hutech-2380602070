# Lớp QuanLySinhVien: quản lý danh sách sinh viên

from SinhVien import SinhVien


class QuanLySinhVien:
    def __init__(self):
        self.listSinhVien = []
        self._idTiepTheo = 1          # mã sinh viên tự động tăng

    def generateID(self):
        # Mỗi sinh viên mới nhận mã lớn hơn mã trước đó 1 đơn vị
        newId = self._idTiepTheo
        self._idTiepTheo += 1
        return newId

    def soLuongSinhVien(self):
        return len(self.listSinhVien)

    def nhapDiem(self):
        # Bắt nhập lại cho đến khi điểm hợp lệ (0 -> 10)
        while True:
            try:
                diem = float(input("Nhập điểm trung bình (hệ 10): "))
                if 0 <= diem <= 10:
                    return diem
                print("Điểm phải nằm trong khoảng từ 0 đến 10.")
            except ValueError:
                print("Điểm phải là một số.")

    def nhapSinhVien(self):
        svId = self.generateID()
        name = input("Nhập tên sinh viên: ")
        sex = input("Nhập giới tính sinh viên: ")
        major = input("Nhập chuyên ngành của sinh viên: ")
        diemTB = self.nhapDiem()
        sv = SinhVien(svId, name, sex, major, diemTB)
        self.xepLoaiHocLuc(sv)
        self.listSinhVien.append(sv)

    def updateSinhVien(self, ID):
        sv = self.findByID(ID)
        if sv is not None:
            sv._name = input("Nhập tên sinh viên: ")
            sv._sex = input("Nhập giới tính sinh viên: ")
            sv._major = input("Nhập chuyên ngành của sinh viên: ")
            sv._diemTB = self.nhapDiem()
            self.xepLoaiHocLuc(sv)
            print("Cập nhật thông tin sinh viên thành công!")
        else:
            print("Sinh viên có ID = {} không tồn tại.".format(ID))

    def sortByID(self):
        self.listSinhVien.sort(key=lambda x: x._id, reverse=False)

    def sortByName(self):
        self.listSinhVien.sort(key=lambda x: x._name.lower(), reverse=False)

    def sortByDiemTB(self):
        self.listSinhVien.sort(key=lambda x: x._diemTB, reverse=False)

    def sortByMajor(self):
        self.listSinhVien.sort(key=lambda x: x._major.lower(), reverse=False)

    def findByID(self, ID):
        for sv in self.listSinhVien:
            if sv._id == ID:
                return sv
        return None

    def findByName(self, keyword):
        listSV = []
        for sv in self.listSinhVien:
            if keyword.upper() in sv._name.upper():
                listSV.append(sv)
        return listSV

    def deleteById(self, ID):
        sv = self.findByID(ID)
        if sv is not None:
            self.listSinhVien.remove(sv)
            return True
        return False

    def xepLoaiHocLuc(self, sv):
        if sv._diemTB >= 8:
            sv._hocLuc = "Giỏi"
        elif sv._diemTB >= 6.5:
            sv._hocLuc = "Khá"
        elif sv._diemTB >= 5:
            sv._hocLuc = "Trung bình"
        else:
            sv._hocLuc = "Yếu"

    def showSinhVien(self, listSV):
        print("{:<6} {:<20} {:<10} {:<15} {:<8} {:<12}".format(
            "ID", "Tên", "Giới tính", "Chuyên ngành", "Điểm TB", "Học lực"))
        for sv in listSV:
            print("{:<6} {:<20} {:<10} {:<15} {:<8} {:<12}".format(
                sv._id, sv._name, sv._sex, sv._major, sv._diemTB, sv._hocLuc))
        print("\n")

    def getListSinhVien(self):
        return self.listSinhVien