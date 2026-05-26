print ("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")
quantity = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
while quantity < 0:
    print ("[LỖI] Số lượng không hợp lệ! Vui lòng nhập 1 con số lớn hơn 0 \n")
    quantity = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
if quantity == 0:
    print ("[LỖI] Không hợp lệ!")
else:
    print (f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {quantity} nhân sự mới!")
print ("--- CHƯƠNG TRÌNH KẾT THÚC ---")
