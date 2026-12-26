print("Chương trình xếp loại học lực")
""" Input : Điểm => float
	Output : Xếp loại học lực => string
	Quy trình :
	-Trường hợp :
	+ 10 < = Điểm <=0:
	Đúng => Tiếp tục so sánh để phân loại
	Sai => Kết thúc chương trình, yêu cầu nhập lại
	+Điểm >= 9.0 
	Đúng => “Xuất sắc”
	Sai =>  Tiếp tục so sánh 
….
+Điểm <= 5.0 => “Yếu” (đây là trường hợp cuối nên ngưng luôn) """

diem = float(input("Nhập điểm trung bình : "))

print("Cách 1")
if diem > 10 or diem < 0:
    print("Kết thúc chương trình, yêu cầu nhập lại")
elif diem >= 9.0:
    print("Xuất sắc")
elif diem >= 8.0:
    print("Giỏi")
elif diem >= 6.5:
    print("Khá")
elif diem >= 5.0:
    print("TB")
elif diem < 5.0:
    print("Yếu")
else:
    print("Không phân loại được, lỗi chưa xác định nguyên nhân")

print("Cách 2")
if 10.0 >= diem >= 9.0:
    print("Xuất sắc")
elif 8.0 >= diem > 9.0:
    print("Giỏi")
elif 6.5 >= diem > 8.0:
    print("Khá")
elif 5.0 >= diem > 6.5:
    print("TB")    
elif 0 >= diem > 5.0:
    print("Yếu")
else:
    print("Không đúng yêu cầu, nhập lại")
    
print("Cách 3")
xep_loai =""
if 10.0 >= diem >= 9.0:
    xep_loai ="Xuất sắc"
elif 8.0 >= diem > 9.0:
    xep_loai = "Giỏi"
elif 6.5 >= diem > 8.0:
   xep_loai = "Khá"
elif 5.0 >= diem > 6.5:
    xep_loai ="TB"
elif 0 >= diem > 5.0:
    xep_loai ="Yếu"
else:
    xep_loai = "Không xác định"
print(f"Học sinh này đạt kết quả là {xep_loai}")


