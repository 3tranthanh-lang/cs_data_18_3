print("Bài 1. Tính thưởng cuối năm")
doanh_thu = float(input("Nhập doanh thu : "))

if doanh_thu > 1000000 :
    thuong = doanh_thu*5/100
elif 500000<= doanh_thu <= 1000000:
    thuong = doanh_thu*3/100
elif doanh_thu < 500000:
    thuong = 0
else:
    thuong = "Không xác định"
print(f"Tiền thưởng = {thuong} USD")