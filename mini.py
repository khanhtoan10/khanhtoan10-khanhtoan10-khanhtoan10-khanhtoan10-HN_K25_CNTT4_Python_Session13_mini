parking_lot = []
next_id = 1

def display_menu():
    print("\n--- QUẢN LÝ BÃI XE - SMART PARKING ---")
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out (Xử lý xe ra & Tính phí)")
    print("5. Thoát chương trình")

while True:
    display_menu()
    choice = input("Nhập lựa chọn của bạn (1-5): ")

    if choice == '1':
        plate = input("Nhập biển số xe: ").strip()
        if not plate:
            print("[Lỗi]: Biển số không được để trống!")
            continue
        
        exists = any(vehicle['plate'] == plate for vehicle in parking_lot)
        if exists:
            print(f"[ERR-01]: Xe có biển số {plate} đã có trong hệ thống!")
            continue

        try:
            v_type = int(input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))
            if v_type not in [1, 2]:
                print("[ERR-02]: Loại xe phải là 1 (Xe máy) hoặc 2 (Ô tô)!")
                continue
            entry_time = int(input("Nhập giờ vào: "))
            
            vehicle = {'id': next_id, 'plate': plate, 'type': v_type, 'entry_time': entry_time}
            parking_lot.append(vehicle)
            next_id += 1
            print("[Thành công]: Đăng ký xe vào thành công!")
        except ValueError:
            print("[Lỗi]: Vui lòng nhập số nguyên cho loại xe và giờ vào!")

    elif choice == '2':
        if not parking_lot:
            print("[Thông báo]: Bãi xe hiện đang trống!")
        else:
            print(f"{'ID':<5} | {'Biển số xe':<15} | {'Loại xe':<10} | {'Giờ vào':<10}")
            print("-" * 50)
            for v in parking_lot:
                type_str = "Xe máy" if v['type'] == 1 else "Ô tô"
                print(f"{v['id']:<5} | {v['plate']:<15} | {type_str:<10} | {v['entry_time']:<10}")

    elif choice == '3':
        plate = input("Nhập biển số xe cần tìm: ").strip()
        vehicle = next((v for v in parking_lot if v['plate'] == plate), None)
        if vehicle:
            print(f"Thông tin chi tiết: {vehicle}")
        else:
            print(f"[ERR-04]: Không tìm thấy biển số {plate} trong hệ thống!")

    elif choice == '4':
        plate = input("Nhập biển số xe cần ra: ").strip()
        target = next((v for v in parking_lot if v['plate'] == plate), None)
        
        if not target:
            print(f"[ERR-04]: Không tìm thấy biển số {plate} trong hệ thống!")
        else:
            try:
                exit_time = int(input("Nhập giờ ra: "))
                if exit_time < target['entry_time']:
                    print("[ERR-03]: Giờ ra phải sau hoặc bằng giờ vào!")
                else:
                    fee = (exit_time - target['entry_time']) * (5000 if target['type'] == 1 else 10000)
                    print(f"Tổng phí phải trả: {fee} VNĐ")
                    parking_lot.remove(target)
                    print(f"[Thành công]: Đã xóa xe ID {target['id']} thành công!")
            except ValueError:
                print("[Lỗi]: Vui lòng nhập giờ ra là số nguyên!")

    elif choice == '5':
        print("Đã thoát chương trình.")
        break
    else:
        print("[ERR-05]: Lựa chọn không hợp lệ, vui lòng nhập 1-5!")