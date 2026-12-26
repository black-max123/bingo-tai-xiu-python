import math
import os
import random
import re
import sys
import time
from datetime import datetime

# Hỗ trợ tiếng Việt UTF-8 và màu ANSI trên Windows Terminal / PowerShell / CMD
if os.name == "nt":
    os.system("")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

THU_MUC = os.path.dirname(os.path.abspath(__file__))
FILE_SO_DU = os.path.join(THU_MUC, "so_du.txt")
FILE_LICH_SU = os.path.join(THU_MUC, "lich_su.txt")
SO_DU_TOI_THIEU = 1000

# Bảng màu ANSI
RESET = "\033[0m"
DAM = "\033[1m"
MO = "\033[2m"
DO = "\033[91m"
XANH_LA = "\033[92m"
VANG = "\033[93m"
XANH_DUONG = "\033[94m"
TIM = "\033[95m"
XANH_NGOC = "\033[96m"
TRANG = "\033[97m"

CHIEU_RONG = 64
ANSI_RE = re.compile(r"\033\[[0-9;]*m")


# ==================== TIỆN ÍCH GIAO DIỆN ====================

def do_dai_hien_thi(chuoi):
    return len(ANSI_RE.sub("", chuoi))


def xoa_man_hinh():
    if sys.stdout.isatty():
        os.system("cls" if os.name == "nt" else "clear")


def tam_dung():
    if sys.stdin.isatty():
        input(f"\n{MO}  Nhấn Enter để tiếp tục...{RESET}")


def ke_ngang(trai="╠", giua="═", phai="╣", mau=XANH_NGOC):
    print(f"{mau}{trai}{giua * (CHIEU_RONG - 2)}{phai}{RESET}")


def in_giua(noi_dung, mau="", vien=XANH_NGOC, doc="║"):
    noi_dung_mau = f"{mau}{noi_dung}{RESET}" if mau else noi_dung
    trong = CHIEU_RONG - 2 - do_dai_hien_thi(noi_dung_mau)
    trai = max(0, trong // 2)
    phai = max(0, trong - trai)
    print(f"{vien}{doc}{RESET}{' ' * trai}{noi_dung_mau}{' ' * phai}{vien}{doc}{RESET}")


def in_trai(noi_dung, mau="", vien=XANH_NGOC, le=2, doc="║"):
    noi_dung_mau = f"{mau}{noi_dung}{RESET}" if mau else noi_dung
    phai = max(0, CHIEU_RONG - 2 - le - do_dai_hien_thi(noi_dung_mau))
    print(f"{vien}{doc}{RESET}{' ' * le}{noi_dung_mau}{' ' * phai}{vien}{doc}{RESET}")


def dinh_dang_lai_lo(gia_tri):
    if gia_tri > 0:
        return f"{XANH_LA}{DAM}+{gia_tri:,.2f}{RESET}"
    if gia_tri < 0:
        return f"{DO}{DAM}{gia_tri:,.2f}{RESET}"
    return f"{MO}0.00{RESET}"


# Giao diện chào mừng khi bắt đầu
def hien_thi_giao_dien():
    xoa_man_hinh()
    banner = [
        "██████╗ ██╗███╗   ██╗ ██████╗  ██████╗     ██████╗ ",
        "██╔══██╗██║████╗  ██║██╔════╝ ██╔═══██╗    ╚════██╗",
        "██████╔╝██║██╔██╗ ██║██║  ███╗██║   ██║     █████╔╝",
        "██╔══██╗██║██║╚██╗██║██║   ██║██║   ██║     ╚═══██╗",
        "██████╔╝██║██║ ╚████║╚██████╔╝╚██████╔╝    ██████╔╝",
        "╚═════╝ ╚═╝╚═╝  ╚═══╝ ╚═════╝  ╚═════╝     ╚═════╝ ",
    ]
    ke_ngang("╔", "═", "╗")
    in_giua("")
    for dong in banner:
        in_giua(dong, f"{VANG}{DAM}")
    in_giua("")
    in_giua("★  TRÒ CHƠI QUAY SỐ BINGO 3 SỐ  ★", f"{TRANG}{DAM}")
    ke_ngang("╠", "═", "╣")
    in_trai("LUẬT CHƠI:", f"{XANH_NGOC}{DAM}")
    in_trai(f"{VANG}1. Bingo 1 số{RESET}     : Đoán trúng >= 1 số (0-9)  -> {XANH_LA}Nhận x2{RESET}")
    in_trai(f"{VANG}2. Hai số trùng{RESET}   : Đoán trúng đúng 2 số      -> {XANH_LA}Nhận x3{RESET}")
    in_trai(f"{VANG}3. Tài / Xỉu / Hòa{RESET}: Xỉu(0-8) | Hòa(9-18) | Tài(19-27)")
    in_trai(f"                    Đoán đúng thưởng thêm     -> {XANH_LA}+50%{RESET}")
    ke_ngang("╚", "═", "╝")


# Hiển thị bảng điều khiển & menu chính
def hien_thi_menu(so_du_dau, so_du, thang, thua):
    xoa_man_hinh()
    chenh_lech = so_du - so_du_dau
    tong_van = thang + thua

    ke_ngang("╔", "═", "╗")
    in_giua("★  BINGO 3 SỐ  -  BẢNG ĐIỀU KHIỂN  ★", f"{VANG}{DAM}")
    ke_ngang("╠", "═", "╣")
    in_trai(f"Số dư hiện tại : {VANG}{DAM}{so_du:,.2f}{RESET}")
    in_trai(f"Lãi / Lỗ phiên : {dinh_dang_lai_lo(chenh_lech)}")
    in_trai(
        f"Phiên hiện tại : {TRANG}{tong_van} ván{RESET}  ({XANH_LA}Thắng: {thang}{RESET} │ {DO}Thua: {thua}{RESET})"
    )
    ke_ngang("╟", "─", "╢")
    in_trai(f"{XANH_NGOC}[1]{RESET} {TRANG}Bingo 1 số{RESET}         {MO}Đoán >= 1 số (0-9)    │ Nhận x2{RESET}")
    in_trai(f"{XANH_NGOC}[2]{RESET} {TRANG}Hai số trùng{RESET}       {MO}Đoán đúng 2 số trùng  │ Nhận x3{RESET}")
    in_trai(f"{XANH_NGOC}[3]{RESET} {TRANG}Tài / Xỉu / Hòa{RESET}    {MO}Đoán tổng 3 số        │ +50%{RESET}")
    in_trai(f"{XANH_NGOC}[4]{RESET} {TRANG}Số dư & Lịch sử{RESET}    {MO}Xem thống kê phiên chơi{RESET}")
    in_trai(f"{DO}[5]{RESET} {TRANG}Thoát & Lưu file{RESET}   {MO}Lưu số dư và lịch sử{RESET}")
    ke_ngang("╚", "═", "╝")


# Hiển thị 3 thẻ số kết quả dạng khung
def hien_thi_ket_qua_so(kq, so_chon=None):
    dong_tren = []
    dong_giua = []
    dong_duoi = []
    for x in kq:
        mau = f"{XANH_LA}{DAM}" if (so_chon is not None and x == so_chon) else f"{VANG}{DAM}"
        dong_tren.append(f"{mau}┌─────┐{RESET}")
        dong_giua.append(f"{mau}│  {x}  │{RESET}")
        dong_duoi.append(f"{mau}└─────┘{RESET}")

    ke_ngang("╔", "═", "╗", XANH_DUONG)
    in_giua("KẾT QUẢ QUAY SỐ", f"{TRANG}{DAM}", XANH_DUONG)
    ke_ngang("╟", "─", "╢", XANH_DUONG)
    in_giua("   ".join(dong_tren), "", XANH_DUONG)
    in_giua("   ".join(dong_giua), "", XANH_DUONG)
    in_giua("   ".join(dong_duoi), "", XANH_DUONG)
    ke_ngang("╚", "═", "╝", XANH_DUONG)


def hien_thi_thong_bao_ket_qua(trung, thong_diep, so_du):
    mau = XANH_LA if trung else DO
    tieu_de = "★  CHÚC MỪNG! BẠN ĐÃ TRÚNG THƯỞNG  ★" if trung else "✗  RẤT TIẾC! BẠN ĐÃ THUA VÁN NÀY  ✗"
    ke_ngang("┌", "─", "┐", mau)
    in_giua(tieu_de, f"{mau}{DAM}", mau, "│")
    in_giua(thong_diep, TRANG, mau, "│")
    in_giua(f"Số dư mới: {VANG}{DAM}{so_du:,.2f}{RESET}", "", mau, "│")
    ke_ngang("└", "─", "┘", mau)


# Hiển thị thống kê và lịch sử phiên chơi (chức năng 4)
def xem_thong_ke(so_du_dau, so_du, thang, thua, lich_su):
    xoa_man_hinh()
    tong_van = thang + thua
    ti_le = (thang / tong_van * 100) if tong_van > 0 else 0.0

    ke_ngang("╔", "═", "╗")
    in_giua("THỐNG KÊ & LỊCH SỬ PHIÊN CHƠI", f"{VANG}{DAM}")
    ke_ngang("╠", "═", "╣")
    in_trai(f"Số dư ban đầu  : {TRANG}{so_du_dau:,.2f}{RESET}")
    in_trai(f"Số dư hiện tại : {VANG}{DAM}{so_du:,.2f}{RESET}")
    in_trai(f"Lãi / Lỗ       : {dinh_dang_lai_lo(so_du - so_du_dau)}")
    in_trai(
        f"Kết quả        : {tong_van} ván ({XANH_LA}{thang} thắng{RESET} / {DO}{thua} thua{RESET} - {XANH_NGOC}{ti_le:.1f}%{RESET})"
    )
    ke_ngang("╟", "─", "╢")
    in_trai("LỊCH SỬ GẦN ĐÂY (tối đa 8 ván gần nhất):", f"{XANH_NGOC}{DAM}")
    if not lich_su:
        in_trai("(Chưa chơi ván nào trong phiên này)", MO)
    else:
        bat_dau = max(0, len(lich_su) - 8)
        for idx, dong in enumerate(lich_su[bat_dau:], bat_dau + 1):
            mau_dong = XANH_LA if "Trúng" in dong else DO
            # Bỏ phần ' | Dư ...' khi hiển thị trong bảng để không bị cắt mất số tiền thắng/thua
            hien_thi = dong.split(" | Dư ")[0]
            if len(hien_thi) > 54:
                hien_thi = hien_thi[:51] + "..."
            in_trai(f"{MO}#{idx:<2}{RESET} {mau_dong}{hien_thi}{RESET}")
    ke_ngang("╚", "═", "╝")


# Hiển thị bảng tổng kết khi thoát
def hien_thi_tong_ket(so_du_dau, so_du_cuoi, thang, thua):
    print()
    ke_ngang("╔", "═", "╗", VANG)
    in_giua("★  TỔNG KẾT PHIÊN CHƠI  ★", f"{VANG}{DAM}", VANG)
    ke_ngang("╠", "═", "╣", VANG)
    in_trai(f"Số dư ban đầu  : {TRANG}{so_du_dau:,.2f}{RESET}", "", VANG)
    in_trai(f"Số dư cuối cùng: {VANG}{DAM}{so_du_cuoi:,.2f}{RESET}", "", VANG)
    in_trai(f"Tổng lãi / lỗ  : {dinh_dang_lai_lo(so_du_cuoi - so_du_dau)}", "", VANG)
    in_trai(f"Số ván đã chơi : {thang + thua} ({XANH_LA}{thang} thắng{RESET} │ {DO}{thua} thua{RESET})", "", VANG)
    ke_ngang("╟", "─", "╢", VANG)
    in_trai("✓ Đã lưu số dư vào file 'so_du.txt'", XANH_LA, VANG)
    in_trai("✓ Đã lưu lịch sử vào file 'lich_su.txt'", XANH_LA, VANG)
    ke_ngang("╚", "═", "╝", VANG)


# ==================== LƯU / ĐỌC FILE ====================

# Đọc số dư đã lưu từ file (nếu có và đạt mức tối thiểu)
def doc_so_du():
    if os.path.exists(FILE_SO_DU):
        try:
            with open(FILE_SO_DU, "r", encoding="utf-8") as f:
                so_du = float(f.read().strip())
                if math.isfinite(so_du) and so_du >= SO_DU_TOI_THIEU:
                    return so_du
        except ValueError:
            pass
    return None


# Lưu số dư và lịch sử phiên chơi ra file khi kết thúc
def luu_ket_qua(so_du_dau, so_du_cuoi, lich_su):
    with open(FILE_SO_DU, "w", encoding="utf-8") as f:
        f.write(f"{so_du_cuoi:.2f}")

    thoi_gian = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    chenh_lech = so_du_cuoi - so_du_dau
    with open(FILE_LICH_SU, "a", encoding="utf-8") as f:
        f.write(f"=== Phiên chơi: {thoi_gian} ===\n")
        f.write(f"Số dư ban đầu : {so_du_dau:,.2f}\n")
        if lich_su:
            for i, dong in enumerate(lich_su, 1):
                f.write(f"  Ván {i}: {dong}\n")
        else:
            f.write("  (Chưa chơi ván nào)\n")
        f.write(f"Số dư cuối    : {so_du_cuoi:,.2f} (Chênh lệch: {chenh_lech:+,.2f})\n\n")


# ==================== LOGIC TRÒ CHƠI ====================

# Nhập số thực (có kiểm tra lỗi nhập chữ / giá trị không hợp lệ)
def nhap_so_thuc(thong_bao):
    while True:
        try:
            gia_tri = float(input(thong_bao))
            if math.isfinite(gia_tri):
                return gia_tri
        except ValueError:
            pass
        print(f"  {DO}✗ Vui lòng nhập số hợp lệ!{RESET}")


# Quay ngẫu nhiên 3 số 0-9 lưu vào list (kèm hiệu ứng quay)
def quay_bingo():
    kq = [random.randint(0, 9), random.randint(0, 9), random.randint(0, 9)]
    if sys.stdout.isatty():
        print()
        for buoc in range(12):
            so_hien = [
                kq[0] if buoc >= 6 else random.randint(0, 9),
                kq[1] if buoc >= 9 else random.randint(0, 9),
                random.randint(0, 9),
            ]
            dong = f"  {VANG}► Đang quay số...   [ {so_hien[0]} ]   [ {so_hien[1]} ]   [ {so_hien[2]} ]{RESET}"
            print(f"\r{dong}", end="", flush=True)
            time.sleep(0.065)
        print(f"\r{' ' * 56}\r", end="", flush=True)
    return kq


# Nhập tiền cược hợp lệ
def nhap_cuoc(so_du):
    cuoc = nhap_so_thuc(f"  {XANH_NGOC}►{RESET} Tiền cược (tối đa {VANG}{so_du:,.2f}{RESET}): ")
    while cuoc <= 0 or cuoc > so_du:
        cuoc = nhap_so_thuc(f"  {DO}✗ Không hợp lệ! Nhập lại (0 < cược <= {so_du:,.2f}): {RESET}")
    return cuoc


# Chức năng 1 (Bingo 1 số) và 2 (Hai số trùng)
def choi_so(so_du, kieu, lich_su):
    ten_tro = "Bingo 1 số" if kieu == 1 else "Hai số trùng"
    mo_ta = "Trúng >= 1 số - Nhận x2" if kieu == 1 else "Trúng đúng 2 số - Nhận x3"

    print()
    ke_ngang("┌", "─", "┐", TIM)
    in_giua(f"♦  {ten_tro.upper()}  │  {mo_ta}  ♦", f"{TIM}{DAM}", TIM, "│")
    ke_ngang("└", "─", "┘", TIM)

    while True:
        try:
            so = int(input(f"  {XANH_NGOC}►{RESET} Chọn số dự đoán (0-9): "))
            if 0 <= so <= 9:
                break
        except ValueError:
            pass
        print(f"  {DO}✗ Không hợp lệ! Vui lòng chọn số từ 0 đến 9.{RESET}")

    cuoc = nhap_cuoc(so_du)
    kq = quay_bingo()
    hien_thi_ket_qua_so(kq, so_chon=so)

    # kieu=1: trúng >=1 số (x2); kieu=2: trúng đúng 2 số (x3)
    trung = (kieu == 1 and kq.count(so) >= 1) or (kieu == 2 and kq.count(so) == 2)
    if trung:
        nhan = cuoc * (kieu + 1)
        so_du = so_du - cuoc + nhan
        hien_thi_thong_bao_ket_qua(True, f"Bạn chọn [{so}] - Xuất hiện {kq.count(so)} lần! Nhận: {nhan:,.2f}", so_du)
        lich_su.append(
            f"{ten_tro} | Chọn {so} | KQ {kq} | Trúng (+{nhan - cuoc:,.2f}) | Dư {so_du:,.2f}"
        )
    else:
        so_du = so_du - cuoc
        hien_thi_thong_bao_ket_qua(False, f"Bạn chọn [{so}] - Xuất hiện {kq.count(so)} lần. Mất: {cuoc:,.2f}", so_du)
        lich_su.append(
            f"{ten_tro} | Chọn {so} | KQ {kq} | Thua (-{cuoc:,.2f}) | Dư {so_du:,.2f}"
        )
    return so_du, trung


# Chức năng 3: Tài / Xỉu / Hòa
def tai_xiu(so_du, lich_su):
    ten_cua = {"1": "Xỉu", "2": "Hòa", "3": "Tài"}

    print()
    ke_ngang("┌", "─", "┐", TIM)
    in_giua("♦  TÀI / XỈU / HÒA  │  Thưởng +50%  ♦", f"{TIM}{DAM}", TIM, "│")
    in_giua("[1] Xỉu (0-8)   │   [2] Hòa (9-18)   │   [3] Tài (19-27)", TRANG, TIM, "│")
    ke_ngang("└", "─", "┘", TIM)

    cua = input(f"  {XANH_NGOC}►{RESET} Chọn cửa (1/2/3): ").strip()
    while cua not in ten_cua:
        cua = input(f"  {DO}✗ Sai lựa chọn! Chọn lại (1/2/3): {RESET}").strip()

    cuoc = nhap_cuoc(so_du)
    kq = quay_bingo()
    tong = kq[0] + kq[1] + kq[2]

    if tong <= 8:
        ket_qua = "1"
    elif tong <= 18:
        ket_qua = "2"
    else:
        ket_qua = "3"
    ten = ten_cua[ket_qua]

    hien_thi_ket_qua_so(kq)
    trung = cua == ket_qua
    if trung:
        thuong = cuoc * 0.5
        so_du = so_du + thuong
        hien_thi_thong_bao_ket_qua(
            True,
            f"Tổng = {tong} ({ten}) | Chọn: {ten_cua[cua]} | Thưởng +50%: {thuong:,.2f}",
            so_du,
        )
        lich_su.append(
            f"Tài/Xỉu | {ten_cua[cua]} | KQ {kq} ({tong}-{ten}) | Trúng (+{thuong:,.2f}) | Dư {so_du:,.2f}"
        )
    else:
        so_du = so_du - cuoc
        hien_thi_thong_bao_ket_qua(
            False,
            f"Tổng = {tong} ({ten}) | Chọn: {ten_cua[cua]} | Mất: {cuoc:,.2f}",
            so_du,
        )
        lich_su.append(
            f"Tài/Xỉu | {ten_cua[cua]} | KQ {kq} ({tong}-{ten}) | Thua (-{cuoc:,.2f}) | Dư {so_du:,.2f}"
        )
    return so_du, trung


# ==================== CHƯƠNG TRÌNH CHÍNH ====================

def main():
    hien_thi_giao_dien()

    so_du_cu = doc_so_du()
    so_du = None
    if so_du_cu is not None:
        print(f"\n  {XANH_LA}★ Tìm thấy số dư đã lưu: {VANG}{DAM}{so_du_cu:,.2f}{RESET}")
        tiep = input(f"  {XANH_NGOC}►{RESET} Bạn có muốn chơi tiếp không? (c/k): ").strip().lower()
        if tiep in ["c", "y"]:
            so_du = so_du_cu

    if so_du is None:
        print()
        so_du = nhap_so_thuc(
            f"  {XANH_NGOC}►{RESET} Nhập số tiền ban đầu (tối thiểu {VANG}{SO_DU_TOI_THIEU:,}{RESET}, không giới hạn tối đa): "
        )
        while so_du < SO_DU_TOI_THIEU:
            so_du = nhap_so_thuc(
                f"  {DO}✗ Số dư tối thiểu là {SO_DU_TOI_THIEU:,}! Nhập lại: {RESET}"
            )

    so_du_dau = so_du
    lich_su = []
    thang = 0
    thua = 0

    try:
        while True:
            hien_thi_menu(so_du_dau, so_du, thang, thua)
            chon = input(f"\n  {XANH_NGOC}►{RESET} Chọn chức năng (1-5): ").strip()

            if chon in ["1", "2", "3"] and so_du <= 0:
                print(f"\n  {DO}{DAM}✗ Bạn đã hết tiền! Hãy thoát để bắt đầu phiên mới.{RESET}")
                tam_dung()
            elif chon == "1":
                so_du, trung = choi_so(so_du, 1, lich_su)
                thang += int(trung)
                thua += int(not trung)
                tam_dung()
            elif chon == "2":
                so_du, trung = choi_so(so_du, 2, lich_su)
                thang += int(trung)
                thua += int(not trung)
                tam_dung()
            elif chon == "3":
                so_du, trung = tai_xiu(so_du, lich_su)
                thang += int(trung)
                thua += int(not trung)
                tam_dung()
            elif chon == "4":
                xem_thong_ke(so_du_dau, so_du, thang, thua, lich_su)
                tam_dung()
            elif chon == "5":
                break
            else:
                print(f"\n  {DO}✗ Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.{RESET}")
                tam_dung()
    except (KeyboardInterrupt, EOFError):
        print(f"\n  {VANG}► Đã dừng chương trình.{RESET}")
    finally:
        luu_ket_qua(so_du_dau, so_du, lich_su)
        hien_thi_tong_ket(so_du_dau, so_du, thang, thua)


if __name__ == "__main__":
    main()
