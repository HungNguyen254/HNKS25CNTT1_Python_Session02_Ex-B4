# input đầu vào: tuổi(kiểu dữ liệu:int),huyết áp tâm thu(kiểu dữu liệu:int),đường huyết(kiểu dữ liệu: int)
# triển khai code
patient_age = int(input('Nhập tuổi của bệnh nhân: '))
Systolic_Blood_Pressure = int(input('Nhập huyết áp tâm thu của bệnh nhân: '))
blood_sugar = int(input('Nhập đường huyết của bệnh nhân: '))
if patient_age < 75 and 90 <= Systolic_Blood_Pressure <= 140 and blood_sugar < 150:
    print('ĐỦ ĐIỀU KIỆN PHẪU THUẬT')
else:
    print('KHÔNG ĐỦ ĐIỀU KIỆN PHẪU THUẬT')
    