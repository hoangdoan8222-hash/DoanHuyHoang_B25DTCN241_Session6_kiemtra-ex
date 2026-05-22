#Khởi động - Phân loại tình trạng hàng hóa
so_luong=int(input('Số lượng nhập tồn kho:'))

if so_luong >=50:
    print("Tình trạng: Hàng đầy kho")
elif so_luong >= 10:
    print("Tình trạng: Mức an toàn")
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")

#Vận dụng - Thống kê hàng lỗi thu hồi
total_error = 0

while True:
    defect = int(input("Nhập số lượng hàng lỗi của quầy (-1 để kết thúc): "))

    if defect == -1:
        break

    total_error += defect

print("Tổng số hàng lỗi thu hồi trong ngày là:", total_error)

#Nâng cao - Xác thực lệnh xuất kho
ton_kho = 100

while True:
    so_luong_xuat = int(input("Nhập số lượng muốn xuất: "))

    if so_luong_xuat < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
    elif so_luong_xuat <0:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else:
        ton_kho-=so_luong_xuat
        print('Xuat kho thanh cong!')
        print('Ton kho con lai :', ton_kho)
        break





    

   
