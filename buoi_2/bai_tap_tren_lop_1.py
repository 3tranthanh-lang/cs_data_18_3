print("Bài 1. Đánh giá tình hình tài chính")
doanh_thu = 120000
chi_phi = 130000

loi_nhuan = doanh_thu - chi_phi

if loi_nhuan > 0 :
    print(f"Lãi: Số tiền lãi là {loi_nhuan} USD ")
elif loi_nhuan < 0 : 
    print(f"Lỗ: Số tiền lỗ là {loi_nhuan} USD")
else:
    print("Không xác định được lợi nhuận")