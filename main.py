# Hệ Thống Quản Lý Kho Máu (Blood Bank Management System)

# GLOBAL VARIABLES
blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


# STRING FUNCTIONS
def split_blood_data(blood_bag: str):
    """
    Tách dữ liệu túi máu
    """
    return blood_bag.split("-")


def normalize_blood_id(blood_id: str):
    """
    Chuẩn hóa mã túi máu
    """
    return blood_id.strip().upper()


def normalize_donor_name(name: str):
    """
    Chuẩn hóa tên người hiến
    """
    return name.strip().title()


def normalize_blood_group(blood_group: str):
    """
    Chuẩn hóa nhóm máu
    """
    return blood_group.strip().upper()


def create_blood_record(
    blood_id: str,
    donor_name: str,
    blood_group: str,
    volume: str,
    expiry_date: str
):
    """
    Tạo chuỗi dữ liệu túi máu
    """
    return "-".join([
        blood_id,
        donor_name,
        blood_group,
        volume,
        expiry_date
    ])


# VALIDATION FUNCTIONS
def is_empty(text: str):
    """
    Kiểm tra chuỗi rỗng
    """
    return text.strip() == ""


def is_valid_volume(volume: str):
    """
    Kiểm tra thể tích hợp lệ
    """
    return volume.isdigit() and int(volume) > 0


def find_blood_index(inventory: list, blood_id: str):
    """
    Tìm vị trí túi máu trong kho
    """
    for index, blood_bag in enumerate(inventory):

        if blood_bag.startswith(f"{blood_id}-"):
            return index

    return -1


# DISPLAY FUNCTIONS
def display_inventory(inventory: list):
    """
    Hiển thị danh sách kho máu
    """
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("\n--- DANH SÁCH KHO MÁU ---")

    print(
        "Mã Túi | Người Hiến       | "
        "Nhóm Máu | Thể Tích | Ngày Hết Hạn"
    )

    print("-" * 62)

    total_volume = 0

    for blood_bag in inventory:

        parts = split_blood_data(blood_bag)

        blood_id = parts[0]
        donor_name = parts[1]
        blood_group = parts[2]
        volume = parts[3]
        expiry_date = parts[4]

        total_volume += int(volume)

        print(
            f"{blood_id:<7} | "
            f"{donor_name:<17} | "
            f"{blood_group:<9} | "
            f"{volume:<8} ml | "
            f"{expiry_date}"
        )

    print("-" * 62)

    print(
        f"Tổng thể tích máu trong kho: "
        f"{total_volume} ml."
    )


# ADD FUNCTIONS
def add_blood_bag(inventory: list):
    """
    Thêm túi máu mới vào kho
    """
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    blood_id = normalize_blood_id(
        input("Nhập mã túi máu mới: ")
    )

    if is_empty(blood_id):
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    if find_blood_index(inventory, blood_id) != -1:
        print(
            f"\nLỗi: Mã túi máu {blood_id} "
            f"đã tồn tại! Vui lòng nhập mã khác."
        )
        return

    donor_name = normalize_donor_name(
        input("Nhập tên người hiến: ")
    )

    if is_empty(donor_name):
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    blood_group = normalize_blood_group(
        input("Nhập nhóm máu: ")
    )

    volume = input("Nhập thể tích (ml): ").strip()

    if not is_valid_volume(volume):
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry_date = input(
        "Nhập ngày hết hạn (DD/MM/YYYY): "
    ).strip()

    blood_record = create_blood_record(
        blood_id,
        donor_name,
        blood_group,
        volume,
        expiry_date
    )

    inventory.append(blood_record)

    print(
        f"\nThành công: Đã nhập túi máu "
        f"{blood_id} vào kho!"
    )

    print("\nSau khi chuẩn hóa, dữ liệu được lưu vào list là:")

    print(blood_record)


# UPDATE FUNCTIONS
def update_expiry(inventory: list):
    """
    Cập nhật ngày hết hạn túi máu
    """
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    blood_id = normalize_blood_id(
        input("Nhập mã túi máu cần cập nhật: ")
    )

    if is_empty(blood_id):
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_index(inventory, blood_id)

    if index == -1:
        print(
            f"\nLỗi: Không tìm thấy túi máu "
            f"{blood_id} trong kho!"
        )
        return

    new_expiry = input(
        "Nhập ngày hết hạn mới: "
    ).strip()

    parts = split_blood_data(inventory[index])

    parts[4] = new_expiry

    updated_record = "-".join(parts)

    inventory[index] = updated_record

    print(
        f"\nThành công: Đã cập nhật ngày hết hạn "
        f"cho túi máu {blood_id}!"
    )


# REMOVE FUNCTIONS
def remove_blood_bag(inventory: list):
    """
    Xóa túi máu khỏi kho
    """
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    blood_id = normalize_blood_id(
        input("Nhập mã túi máu cần xuất/hủy: ")
    )

    if is_empty(blood_id):
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_index(inventory, blood_id)

    if index == -1:
        print(
            f"\nLỗi: Không tìm thấy túi máu "
            f"{blood_id} trong kho!"
        )
        return

    inventory.pop(index)

    print(
        f"\nThành công: Đã xuất túi máu "
        f"{blood_id} khỏi kho!"
    )


# MENU
while True:

    print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
    print("1. Xem danh sách túi máu trong kho")
    print("2. Nhập túi máu mới")
    print("3. Gia hạn / Sửa ngày hết hạn")
    print("4. Xuất / Hủy túi máu")
    print("5. Thoát chương trình")
    print("========================================")

    choice = input("Chọn chức năng (1-5): ").strip()

    match choice:

        case "1":
            display_inventory(blood_inventory)

        case "2":
            add_blood_bag(blood_inventory)

        case "3":
            update_expiry(blood_inventory)

        case "4":
            remove_blood_bag(blood_inventory)

        case "5":
            print(
                "Cảm ơn bác sĩ đã sử dụng hệ thống. "
                "Hẹn gặp lại!"
            )
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1-5!"
            )