from datetime import datetime

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

# Phân tích Input/Output
# patient_records là List chứa các chuỗi
# Mỗi chuỗi có cấu trúc:
# Mã BN - Tên BN - Năm sinh - Chẩn đoán

# Hàm display_records(records)
# Input: records (list)
# Output: None
# Chức năng: Hiển thị danh sách hồ sơ bệnh án

# Hàm find_patient_index(records, patient_id)
# Input: records (list), patient_id (str)
# Output: index (int)
# Chức năng: Tìm vị trí bệnh nhân theo mã

# Hàm add_patient(records)
# Input: records (list)
# Output: None
# Chức năng: Thêm hồ sơ mới

# Hàm update_diagnosis(records)
# Input: records (list)
# Output: None
# Chức năng: Cập nhật chẩn đoán bệnh

# Hàm generate_age_report(records)
# Input: records (list)
# Output: None
# Chức năng: Thống kê bệnh nhân theo độ tuổi

def find_patient_index(records, patient_id):
    patient_id = patient_id.strip().upper()

    for index, record in enumerate(records):
        if record.startswith(patient_id + "-"):
            return index

    return -1


def display_records(records):
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("\n--- DANH SÁCH BỆNH NHÂN ---")

    for i, record in enumerate(records):
        data = record.split("-")

        patient_id = data[0]
        patient_name = data[1]
        birth_year = data[2]
        diagnosis = data[3]

        print(
            f"{i+1}. [{patient_id}] "
            f"{patient_name:<20} | "
            f"Năm sinh: {birth_year} | "
            f"Chẩn đoán: {diagnosis}"
        )


def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ")
    patient_name = patient_name.replace("-", " ").strip().title()

    if patient_name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    current_year = datetime.now().year

    birth_year = input("Nhập năm sinh: ").strip()

    if not birth_year.isdigit():
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return

    birth_year = int(birth_year)

    if birth_year < 1900 or birth_year > current_year:
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return

    diagnosis = input("Nhập chẩn đoán: ")
    diagnosis = diagnosis.replace("-", " ").strip().capitalize()

    if diagnosis == "":
        print("Chẩn đoán không được để trống!")
        return

    new_record = "-".join([
        patient_id,
        patient_name,
        str(birth_year),
        diagnosis
    ])

    records.append(new_record)

    print("Thêm hồ sơ bệnh nhân thành công!")
    print(new_record)


def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    ).strip().upper()

    index = find_patient_index(records, patient_id)

    if index == -1:
        print(
            f"Không tìm thấy bệnh nhân mang mã {patient_id}!"
        )
        return

    data = records[index].split("-")

    print(f"\nTìm thấy bệnh nhân: {data[1]}")
    print(f"Chẩn đoán hiện tại: {data[3]}")

    new_diagnosis = input(
        "Nhập chẩn đoán mới: "
    )

    new_diagnosis = (
        new_diagnosis.replace("-", " ")
        .strip()
        .capitalize()
    )

    if new_diagnosis == "":
        print("Chẩn đoán không được để trống!")
        return

    data[3] = new_diagnosis

    records[index] = "-".join(data)

    print("Cập nhật chẩn đoán thành công!")
    print(records[index])


def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")

    current_year = datetime.now().year

    child = 0
    adult = 0
    elderly = 0

    for record in records:
        data = record.split("-")

        birth_year = int(data[2])

        age = current_year - birth_year

        if age < 16:
            child += 1
        elif age <= 60:
            adult += 1
        else:
            elderly += 1

    print(f"Trẻ em: {child} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")


def main():
    while True:
        choice = input("""
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
==================================================
Chọn chức năng (1-5):
""")

        match choice:
            case "1":
                display_records(patient_records)

            case "2":
                add_patient(patient_records)

            case "3":
                update_diagnosis(patient_records)

            case "4":
                generate_age_report(patient_records)

            case "5":
                print(
                    "Cảm ơn bác sĩ đã sử dụng hệ thống!"
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!"
                )


main()