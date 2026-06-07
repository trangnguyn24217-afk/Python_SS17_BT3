import itertools

teams_list = []
match_schedule = []


def nhap_danh_sach_doi():
    print("\n--- NHẬP DANH SÁCH ---")
    raw = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    danh_sach = [ten.strip().upper() for ten in raw.split(',') if ten.strip()]

    # Bẫy 3: Lọc tên đội trùng lặp (giữ thứ tự)
    da_seen = set()
    unique = []
    for ten in danh_sach:
        if ten not in da_seen:
            da_seen.add(ten)
            unique.append(ten)

    if len(unique) < len(danh_sach):
        print(f"⚠ Phát hiện tên trùng lặp, đã lọc bỏ.")

    global teams_list, match_schedule
    teams_list = unique
    match_schedule = []  # Reset lịch khi nhập đội mới
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")


def tao_lich_thi_dau():
    # Bẫy 1: Số lượng đội không đủ
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return

    global match_schedule
    match_schedule = [f"{a} vs {b}" for a, b in itertools.combinations(teams_list, 2)]

    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    for i, tran in enumerate(match_schedule, 1):
        print(f"{i}. {tran}")
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")


def tao_ma_tran_dau():
    # Bẫy 2: Chưa tạo lịch thi đấu
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return

    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    for i, tran in enumerate(match_schedule, 1):
        doi_a, doi_b = tran.split(' vs ')
        # Cắt 3 ký tự đầu, padding bằng 'X' nếu thiếu
        ma_a = f"{doi_a[0:3]:X<3}"
        ma_b = f"{doi_b[0:3]:X<3}"
        match_id = f"M{i:02d}-{ma_a}-{ma_b}"
        print(f"Trận {i} ({tran}) -> ID: {match_id}")


def hien_thi_menu():
    print("\n============= ESPORTS MATCHMAKER =============")
    print("1. Nhập danh sách Đội tuyển")
    print("2. Tạo lịch thi đấu (Combinations)")
    print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
    print("4. Đóng hệ thống")
    print("==============================================")


def main():
    while True:
        hien_thi_menu()
        chon = input("Chọn chức năng (1-4): ").strip()

        if chon == '1':
            nhap_danh_sach_doi()
        elif chon == '2':
            tao_lich_thi_dau()
        elif chon == '3':
            tao_ma_tran_dau()
        elif chon == '4':
            print("Hệ thống đã đóng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main()