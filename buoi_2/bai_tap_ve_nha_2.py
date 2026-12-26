print("Bài 2. Phân loại lợi nhuận")

loi_nhuan = float(input("Lợi nhuận sau thuế : "))

if loi_nhuan > 100000:
    print("Lợi nhuận cao")
elif 50000 <= loi_nhuan <=100000:
    print("Lợi nhuận trung bình")
elif loi_nhuan < 50000:
    print("Lợi nhuận thấp")
else:
    print("Có lỗi xảy ra")