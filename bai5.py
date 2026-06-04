er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]

def display_dashboard(patients):
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return
    print("--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")
    for index, patient in enumerate(patients, start=1):
        infor = patient.split("|")
        print(f"{index}. [{infor[0]:<5}] {infor[1]:<15} | Nhịp tim: {f'{infor[2].replace("HR:","")} bpm':<7} | Nhiệt độ: {infor[3].replace("TEMP:","")} °C")
    print("-----------------------------------------------------------------")

def find_patient_index(id_inp, patient_list):
    for index, patient in enumerate(patient_list):
        if patient.startswith(id_inp + "|"):
            return index
    return -1

def validate_int(num):
    if num.isdigit():
        return True
    else:
        return False
    
def validate_float(num):
    try:
        num = float(num)
        return True
    except:
        return False


def admit_patient(patients):
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")
    id_inp = input("Nhập mã ER: ").strip().upper()
    if not id_inp:
        print("Mã bệnh nhân không được để trống!")
        return
    elif find_patient_index(id_inp, patients) != -1:
        print("Mã ca cấp cứu đã tồn tại!")
        return
    name_inp = input("Nhập tên bệnh nhân: ").strip().title()
    if not name_inp:
        print("Tên bệnh nhân không được để trống!")
        return
    heart_rate = input("Nhập nhịp tim HR:")
    if validate_int(heart_rate):
        heart_rate = int(heart_rate)
        if heart_rate <= 0:
            print("Nhịp tim lỗi!!!!")
            return
        heart_rate = "HR:" + str(heart_rate)
    else:
        print("Nhịp tim không hợp lệ, vui lòng nhập lại!")
        return
    temp_inp = input("Nhập nhiệt độ TEMP: ")
    if validate_float(temp_inp):
        if  float(temp_inp) <= 36.5:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            return
        else:
            temp_inp = "TEMP:" + temp_inp
    else:
        print("Nhiệt độ không hợp lệ, vui lòng nhập lại!")

    new = [id_inp, name_inp, heart_rate, temp_inp]
    new = "|".join(new)
    patients.append(new)
    print("Tiếp nhận ca cấp cứu mới thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(new)
    
def update_vitals(patients):
    print("--- CẬP NHẬT LẠI SINH HIỆU ---")
    id_inp = input("Nhập mã ER cần cập nhật: ").strip().upper()
    
    index = find_patient_index(id_inp, patients)
            
    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return
        
    infor = patients[index].split("|")
    print(f"Tìm thấy bệnh nhân: {infor[1]}")
    print(f"Sinh hiệu hiện tại: {infor[2]} | {infor[3]}")
    print("Bạn muốn cập nhật:\n1. Nhịp tim HR\n2. Nhiệt độ TEMP")
    choice = input("Chọn loại sinh hiệu: ").strip()
    
    if choice == '1':
        new_hr = input("Nhập nhịp tim mới: ")
        if validate_int(new_hr) and int(new_hr) > 0:
            infor[2] = "HR:" + new_hr
            patients[index] = "|".join(infor)
            print("\nCập nhật nhịp tim thành công!")
        else:
            print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            
    elif choice == '2':
        new_temp = input("Nhập nhiệt độ mới: ")
        if validate_float(new_temp) and float(new_temp) >= 36.5:
            infor[3] = "TEMP:" + new_temp
            patients[index] = "|".join(infor)
            print("\nCập nhật nhiệt độ thành công!")
        else:
            print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
    else:
        print("\nLựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")
        
        
def trigger_red_alert(patients):
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return
        
    critical_list = []
    for patient in patients:
        infor = patient.split("|")
        hr_val = int(infor[2].replace("HR:", ""))
        temp_val = float(infor[3].replace("TEMP:", ""))
        
        if hr_val > 100 or temp_val >= 39.0:
            critical_list.append(patient)
            
    if critical_list:
        print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")
        for index, patient in enumerate(critical_list, start=1):
            infor = patient.split("|")
            hr_str = infor[2].replace("HR:", "")
            temp_str = infor[3].replace("TEMP:", "")
            print(f"{index}. [{infor[0]}] {infor[1]:<15} | HR: {hr_str} bpm | TEMP: {temp_str} °C | CẦN XỬ LÝ KHẨN CẤP")
        print("-----------------------------------------------------")
        print(f"Tổng số ca nguy kịch: {len(critical_list)}")
    else:
        print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")

def discharge_patient(patients):
    print("--- XUẤT VIỆN / CHUYỂN KHOA ---")
    id_inp = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()
    
    if not id_inp:
        print("Mã ER không được để trống!")
        return
        
    index = find_patient_index(id_inp, patients)
            
    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return
        
    name = patients[index].split("|")[1]
    patients.pop(index)
    print(f"Đã chuyển khoa thành công cho bệnh nhân {name}!")
    
    
def main():
    while True:
        choice = input("""
===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====
1. Bảng theo dõi bệnh nhân
2. Tiếp nhận ca cấp cứu mới
3. Cập nhật lại sinh hiệu
4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch
5. Xuất viện / Chuyển khoa
6. Thoát chương trình
=================================================
Chọn chức năng (1-6): """)
        
        if choice.isdigit():
            choice = int(choice)
        else:
            print("Hãy nhập số nguyên 1-6")
            continue
        match choice:
            case 1:
                display_dashboard(er_patients)
                
            case 2:
                admit_patient(er_patients)
                
            case 3:
                update_vitals(er_patients)
                
            case 4:
                trigger_red_alert(er_patients)
                
            case 5:
                discharge_patient(er_patients)
                
            case 6:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
main()