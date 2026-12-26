print("Bai 2. Tính số tiền trả góp")

P = 1000000 #Số tiền vay
r_nam = 12/100 #Lãi suất hàng năm
r =r_nam/12 #Lãi suất hàng tháng
n = 24 #số tháng

tu_so = P * r * (1+r)**n
mau_so = ((1+r)**n) -1
EMI = tu_so / mau_so #Số tiền trả góp hàng tháng

print(f"Số tiền trả hàng tháng : {EMI}")
