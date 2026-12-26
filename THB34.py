class SinhVien:
    def __init__(self, MSSV, Ten, Lop):
        self.MSSV = MSSV
        self.Ten = Ten
        self.Lop = Lop
        self.Diem = []
    def ThemDiem(self, diem):
        if 0 <= diem <= 10:
            self.Diem.append(diem)
        else:
            print('Điểm phải từ 0 đến 10')
    def TinhDiemTrungBinh(self):
        if len(self.Diem) == 0:
            return 0
        else:
            return sum(self.Diem) / len(self.Diem)
    def HienThiThongTin(self):
        print(f'MSSV: {self.MSSV}')
        print(f'Tên: {self.Ten}')
        print(f'Lớp: {self.Lop}')
        print(f'Điểm: {self.Diem}')
        print(f'Điểm trung bình: {self.TinhDiemTrungBinh():.2f}')
sv = SinhVien('2026001', 'Nguyen Van A', 'OTO01')
sv.ThemDiem(8)
sv.ThemDiem(7.5)
sv.ThemDiem(9)
sv.HienThiThongTin()