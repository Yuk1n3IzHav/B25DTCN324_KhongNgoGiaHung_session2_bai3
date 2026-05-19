# INPUT: Tên (str), tuổi (str)
# OUPUT: Tên (str), tuổi (int), kết quả phân luồng
# Giải pháp: if kiểm tra tính hợp lệ đầu vào
#            else in thông tin bệnh nhân

print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')
name = input('Nhập tên bệnh nhân: ').strip()
age = int(input('Nhập tuổi bệnh nhân: '))

if name == '':
    print('Không được bỏ trống tên!!')
elif age < 0 and age > 150:
    print('Tuổi được nhập không hợp lệ!!')
else:
    print('--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---')
    print(f'Tên: {name}')
    print(f'Tuổi: {age}')
    if age >= 80: 
        print('ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.')
    elif age < 6:
        print('ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.')
    else:
        print('KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.')