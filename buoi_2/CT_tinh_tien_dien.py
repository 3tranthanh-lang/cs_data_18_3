print("Chương trình tính tiền điện")
#Input : So kWh
#Output : Tien dien phai tra
#Process : 
# Trường hợp nhỏ hơn 0
# => Đúng => thông báo lỗi và không thực hiện tính toán
# => Tiếp tục tính toán
# TH số kWh <= 50:
# => Tổng tiền = 1800 * số kWh
# TH 51 <= số kWh <= 100:
# => Tổng tiền = 2000 * số kWh
# TH 101 <= số kWh <= 200:
# => Tổng tiền = 2500 * số kWh
# TH số kWh > 200:
# => Tổng tiền = 3000 * số kWh
so_kWh = float(input("Nhập số kWh đã sử dụng : "))
print("Cách 1")
tien = 0
don_gia = 0
if 0 <= so_kWh <=50:
    don_gia = 1800
    tien = so_kWh * don_gia
elif 51 <= so_kWh <= 100:
    don_gia = 2000
    tien = so_kWh*don_gia
elif 101 <= so_kWh <= 200:
    don_gia = 2500
    tien=so_kWh*don_gia
elif so_kWh > 200:
    don_gia = 3000
    tien = so_kWh*don_gia
else:
    tien = "bị lỗi, không thực hiện tính toán"
print(f"Số điện đã tiêu thụ : {so_kWh} kWh")
print(f"Đơn giá áp dụng {don_gia} VND/kWh")
print(f"Tổng tiền cần trả : {tien}")


print("Cách 2")
if so_kWh < 0 : 
    print("Bị lỗi, không thực hiện tính toán")
elif 0 <= so_kWh <=50:
    print(f"Số điện đã tiêu thụ : {so_kWh} kWh")
    print(f"Đơn giá áp dụng 1800 VND/kWh")
    print(f"Tổng tiền phải trả : {so_kWh * 1_800}")
elif 51 <= so_kWh <= 100:
    print(f"Số điện đã tiêu thụ : {so_kWh} kWh")
    print(f"Đơn giá áp dụng 2000 VND/kWh")
    print(f"Tổng tiền phải trả : {so_kWh * 2_000}")
elif 101 <= so_kWh <= 200:
    print(f"Số điện đã tiêu thụ : {so_kWh} kWh")
    print(f"Đơn giá áp dụng 2500 VND/kWh")
    print(f"Tổng tiền phải trả : {so_kWh * 2_500}")
elif so_kWh > 200:
    print(f"Số điện đã tiêu thụ : {so_kWh} kWh")
    print(f"Đơn giá áp dụng 3000 VND/kWh")
    print(f"Tổng tiền phải trả : {so_kWh * 3_000}") 
else:
    print("Bị lỗi, không thực hiện tính toán")

print("Cách 3.Chương trình tính tiền điện lũy tiến")

if so_kWh < 0:
    print("Bị lỗi, không thực hiện tính toán")
elif so_kWh <= 50:
    tien = 50*1800
elif 51 <= so_kWh <= 100:
    tien = 50*1800 + (so_kWh-50)*2000
elif 101 <= so_kWh <= 200:
    tien = 50 *1800 + 50*2000+ (so_kWh - 100)*2500
elif so_kWh> 200:
    tien = 50 *1800 + 50*2000+ 100 *2500 + (so_kWh-200)*3000
else:
    tien = "Bị lỗi, không thực hiện tính toán"
print(f"Tổng tiền cần trả : {tien}")

print("Cách 4.Chương trình tính tiền điện lũy tiến -thầy làm")

if so_kWh > 200:
    so_kWh_can_tinh = so_kWh -200
    tien += so_kWh_can_tinh*3000
    so_kWh -= so_kWh_can_tinh
if 101 <= so_kWh <= 200:
    so_kWh_can_tinh =so_kWh-100
    tien += min(so_kWh_can_tinh-100,100)*2500
    so_kWh -= so_kWh_can_tinh
if 51 <= so_kWh <= 100:
    so_kWh_can_tinh =so_kWh - 50
    tien += min(so_kWh_can_tinh-50,50)*2000
    so_kWh -= so_kWh_can_tinh
#if 0<=so_kWh <= 50:
if 50 >= so_kWh >=0:
    tien += so_kWh*1800
    

    

    


print(f"Số tiền điện phải trả {tien}")
