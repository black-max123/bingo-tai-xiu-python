import random


# Quay ngẫu nhiên 3 số 0-9 lưu vào list
def quay_bingo():
    return [random.randint(0, 9), random.randint(0, 9), random.randint(0, 9)]


# Nhập tiền cược hợp lệ
def nhap_cuoc(so_du):
    cuoc = float(input("Tiền cược: "))
    while cuoc <= 0 or cuoc > so_du:
        cuoc = float(input("Không hợp lệ! Nhập lại: "))
    return cuoc


# Chức năng 1 (Bingo 1 số) và 2 (Hai số trùng)
def choi_so(so_du, kieu):
    so = int(input("Chọn số (0-9): "))
    while so < 0 or so > 9:
        so = int(input("Không hợp lệ! Chọn lại (0-9): "))
    cuoc = nhap_cuoc(so_du)
    kq = quay_bingo()
    print("Kết quả:", kq)

    # kieu=1: trúng >=1 số (x2); kieu=2: trúng đúng 2 số (x3)
    if (kieu == 1 and kq.count(so) >= 1) or (kieu == 2 and kq.count(so) == 2):
        nhan = cuoc * (kieu + 1)
        so_du = so_du - cuoc + nhan
        print("Trúng! Nhận:", nhan)
    else:
        so_du = so_du - cuoc
        print("Thua! Mất:", cuoc)
    print("Số dư:", so_du)
    return so_du


# Chức năng 3: Tài / Xỉu / Hòa
def tai_xiu(so_du):
    cua = input("Chọn (1.Xỉu | 2.Hòa | 3.Tài): ")
    while cua not in ["1", "2", "3"]:
        cua = input("Sai! Chọn lại (1/2/3): ")
    cuoc = nhap_cuoc(so_du)
    kq = quay_bingo()
    tong = kq[0] + kq[1] + kq[2]

    if tong <= 8:
        ket_qua = "1"
        ten = "Xỉu"
    elif tong <= 18:
        ket_qua = "2"
        ten = "Hòa"
    else:
        ket_qua = "3"
        ten = "Tài"

    print("Kết quả:", kq, "| Tổng:", tong, "->", ten)
    if cua == ket_qua:
        so_du = so_du + cuoc * 0.5
        print("Trúng! Thưởng thêm 50%:", cuoc * 0.5)
    else:
        so_du = so_du - cuoc
        print("Thua! Mất:", cuoc)
    print("Số dư:", so_du)
    return so_du


# Chương trình chính
so_du = float(input("Nhập tiền ban đầu: "))
while so_du <= 0:
    so_du = float(input("Phải > 0! Nhập lại: "))

while True:
    print("\n1.Bingo 1 số | 2.Hai số trùng | 3.Tài/Xỉu/Hòa | 4.Số dư | 5.Thoát")
    chon = input("Chọn (1-5): ")
    if chon in ["1", "2", "3"] and so_du <= 0:
        print("Bạn đã hết tiền!")
    elif chon == "1":
        so_du = choi_so(so_du, 1)
    elif chon == "2":
        so_du = choi_so(so_du, 2)
    elif chon == "3":
        so_du = tai_xiu(so_du)
    elif chon == "4":
        print("Số dư hiện tại:", so_du)
    elif chon == "5":
        print("Tạm biệt! Số dư cuối:", so_du)
        break
    else:
        print("Lựa chọn không hợp lệ!")
