import random

full_name = str(input("Nhập tên bệnh nhân: "))
gender = str(input("Nhập giới tính: "))
date_of_birth = int(input("Nhập năm sinh: "))
phone_number = str(input("Nhập số điện thoại: "))
email = str(input("Nhập email: "))
current_symptom = str(input("Nhập triệu chứng ban đầu: "))
fee = float(input("Nhập chi phí khám: "))

patient_code = "BN" + str(date_of_birth) + str(random.randint(100, 999))

print("--- Thẻ Bệnh Nhân ---")
print("Mã BN              :", patient_code, type(patient_code))
print("Tên                :", full_name, type(full_name))
print("Giới tính          :", gender, type(gender))
print("Năm sinh           :", date_of_birth, type(date_of_birth))
print("Điện thoại         :", phone_number, type(phone_number))
print("Email              :", email, type(email))
print("Triệu chứng ban đầu:", current_symptom, type(current_symptom))
print(f"Chi phí            : {fee} VND", type(patient_code))
