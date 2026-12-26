class TaiKhoanNganHang:
    def __init__(self, STK, So_du=0):
        self.STK = STK
        self.So_du = So_du
    def NapTien(self, so_tien):
        if so_tien > 0:
            self.So_du += so_tien
            print(f'Đã nạp {so_tien}')
        else:
            print('Số tiền nạp phải lớn hơn 0')
    def RutTien(self, so_tien):
        if so_tien <= 0:
            print('Số tiền rút phải lớn hơn 0')
        elif so_tien > self.So_du:
            print('Số dư không đủ')
        else:
            self.So_du -= so_tien
            print(f'Đã rút {so_tien}')
    def HienThi(self):
        print(f'STK: {self.STK} - Số dư: {self.So_du}')
tk = TaiKhoanNganHang('123456', 1000)
tk.HienThi()
tk.NapTien(500)
tk.RutTien(300)
tk.HienThi()