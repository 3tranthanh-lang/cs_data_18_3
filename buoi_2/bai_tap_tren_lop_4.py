print("Bài 4. Tính lãi suất tiền gửi")
P = float(input("Nhập số tiền gửi : "))
thoi_han = int(input("Nhập số tháng gửi "))

if thoi_han <= 6 : 
    tong_so_tien = P* (1 + 0.04 * thoi_han/12)
elif 6 < thoi_han <= 12:
    tong_so_tien = P* (1 + 0.05 * thoi_han/12)
elif thoi_han > 12:
    tong_so_tien = P* (1 + 0.06 * thoi_han/12)
else:
    tong_so_tien = 0
print(f"Tổng số tiền ={tong_so_tien} VND")

