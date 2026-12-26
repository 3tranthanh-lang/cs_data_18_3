doanh_thu = 10
chi_phi = 7

#cấu trúc rẽ nhánh : if-else


if doanh_thu > chi_phi: #Code cha
    print("Lời") #Code con (Block)
else:
    print("Lỗ")



#Input : độ C (float)
do_C = float(input("Nhập độ C : "))

#Process : do_F = do_C *1.8 +32
do_F = do_C * 1.8 + 32

#Output : độ F (float)
print(f"Độ F = {do_F}")

#nếu độ F lớn hơn 80 nóng, không nóng
#Input : độ F
#Output : Nóng, không nóng
if do_F > 80 :
    print("Nóng")
else:
    print("Không nóng")
