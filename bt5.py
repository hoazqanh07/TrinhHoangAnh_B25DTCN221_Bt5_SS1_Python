# thông tin cá nhân
patient_name = input(
    "Nhập họ và tên bệnh nhân "
    "(VD: Nguyễn Văn A): "
)

patient_code = input(
    "Nhập mã bệnh nhân "
    "(VD: BN6789): "
)

department_name = input(
    "Nhập khoa/phòng khám"
    "(VD: Khoa Nội/Ngoại): "
)

body_temperature = float(input(
    "Nhập nhiệt độ cơ thể "
    "(VD: 37.5): "
))

heart_rate = int(input(
    "Nhập nhịp tim "
    "(Ví dụ: 85): "
))

body_weight = float(input(
    "Nhập cân nặng (kg) "
    "(Ví dụ: 65.5): "
))

print("\n")
print("           PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("===================================================")

print(f"Họ và tên bệnh nhân : {patient_name}")
print(f"Mã bệnh nhân        : {patient_code}")
print(f"Khoa/Phòng khám     : {department_name}")

print("---------------------------------------------------")

print(f"Nhiệt độ cơ thể     : {body_temperature} độ C")
print(f"Nhịp tim            : {heart_rate} nhịp/phút")
print(f"Cân nặng            : {body_weight} kg")

print("===================================================")
print("Thông báo: Dữ liệu đã được chuẩn hóa thành công!")


print("\n")
print("=== SYSTEM LOG ===")

print(f"patient_name      = {type(patient_name)}")
print(f"patient_code      = {type(patient_code)}")
print(f"department_name   = {type(department_name)}")

print(f"body_temperature  = {type(body_temperature)}")
print(f"heart_rate        = {type(heart_rate)}")
print(f"body_weight       = {type(body_weight)}")

