print("Bài 5. Tính điểm tín dụng")
thu_nhap = float(input("Nhập thu nhập hàng tháng : "))
thoi_gian_su_dung = int(input("Nhập thời gian sử dụng dịch vụ ngân hàng : "))

diem =0 

if thu_nhap > 20000000:
    diem += 50
elif 10000000 <= thu_nhap <= 20000000:
    diem += 30
else:
    diem += 10
    
if thoi_gian_su_dung > 5 :
    diem+= 30
elif 1 <= thoi_gian_su_dung <= 5 : 
    diem+=20
else:
    diem +=10
    
if diem >= 70:
    print(f"Tổng điểm = {diem}, Phân loại = Tốt")
elif 50 <= diem < 70:
    print(f"Tổng điểm = {diem}, Phân loại = Khá")
else:
    print(f"Tổng điểm = {diem}, Phân loại = Yếu")