patients = [
["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def show_patiens(patients):
    if not patients:
        print('Hiện không có bệnh nhân nào đang điều trị!')
        return

    print('\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----\n')

    for index, patient in enumerate(patients, start=1):
        print(
            f'{index}. Mã: {patient[0]} | '
            f'Tên: {patient[1]} | '
            f'Giới tính: {patient[2]} | '
            f'Bệnh: {patient[3]}'
        )

def add_patients(patients):
    code = input("Nhập mã bệnh nhân: ").strip().upper()

    name = input("Nhập tên bệnh nhân: ")
    name = " ".join(name.split()).title()

    gender = input("Nhập giới tính: ").strip().title()

    disease = input("Nhập chẩn đoán bệnh: ")
    disease = " ".join(disease.split()).capitalize()

    patients.append([code, name, gender, disease])

    print("Tiếp nhận bệnh nhân thành công!")
def update_disease(patients):
    code = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    for patient in patients:
        if patient[0] == code:
            print(f"Chẩn đoán hiện tại: {patient[3]}")

            new_disease = input("Nhập chẩn đoán mới: ")
            new_disease = " ".join(new_disease.split()).capitalize()

            patient[3] = new_disease

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy bệnh nhân!")
def search_by_disease(patients):
    disease = input("Nhập tên bệnh cần tìm: ")
    disease = " ".join(disease.split()).capitalize()

    result = []

    for patient in patients:
        if patient[3] == disease:
            result.append(patient)

    if not result:
        print("Không tìm thấy bệnh nhân nào.")
        return

    print(f"\nCó {len(result)} bệnh nhân mắc bệnh '{disease}':\n")

    for index, patient in enumerate(result, start=1):
        print(
            f"{index}. Mã: {patient[0]} | "
            f"Tên: {patient[1]} | "
            f"Giới tính: {patient[2]} | "
            f"Bệnh: {patient[3]}"
        )
while True:
    print(""" 
            === HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI ===
                1.Hien thị danh sách bệnh nhân
                2.Tiếp nhận bệnh nhân mới
                3.Cập nhật chan đoán benh theo mã BN
                4.Tìm kiem va thong ke theo ten benh
                5.Thoat chưong trình
            =========================================
 """)
    choice = input('Nhập vào lựa chọn của bạn: ')
    if not choice.isdigit() or int(choice) not in range(1,6):
        print('Vui lòng nhập lựa chon hợp lệ')
        continue
    if choice == "1":
        show_patiens(patients)

    elif choice == "2":
        add_patients(patients)

    elif choice == "3":
        update_disease(patients)

    elif choice == "4":
        search_by_disease(patients)

    elif choice == "5":
        print("Thoát chương trình!")
        break
