print("Bài 5. Kiểm tra tín dụng")
thu_nhap = float(input("Thu nhập của khách hàng là : "))
trang_thai_no_xau = input("Khách hàng có nợ xấu không (Yes/No) ? ")

if trang_thai_no_xau == "Yes":
    print("Không được duyệt")
elif thu_nhap > 15000000:
    print("Được duyệt")
elif thu_nhap <= 15000000:
    print("Cần xem xét")
else:
    print("Có lỗi xảy ra")
