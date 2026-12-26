print("Bài 3. Tính thuế thu nhập cá nhân")
T = int(input("Thu nhập hàng tháng : "))
thue = 0

if T > 20000000:
    thu_nhap_nop_thue = T-20000000
    thue += thu_nhap_nop_thue* 15/100
    T -= thu_nhap_nop_thue
if 10000000 < T <= 20000000:
    thu_nhap_nop_thue = T-10000000
    thue += thu_nhap_nop_thue * 10/100
    T -= thu_nhap_nop_thue 
if T <= 10000000:
    thue+= T * 5/100
print(f"Thuế phải nộp : {thue}")