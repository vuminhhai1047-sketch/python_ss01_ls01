

# Chương trình ko bị crash nhưng vẫn in ra sai do là gọi biến sai vị trí
# Nguyên nhân gây lỗi là khi mình bắt input cái biến của trong hệ thống tiếp nhận thì phải call đúng biến bạn cần in ra



print(' ---HỆ THỐNG TIẾP NHẬN BỆNH NHÂN--- ')
name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

print(' --- PHIẾU KHÁM BỆNH --- ')
print('Tên bệnh nhân:' , name_patient)
print('Tuổi:' , age )
print('Triệu chứng:' , symptom)

