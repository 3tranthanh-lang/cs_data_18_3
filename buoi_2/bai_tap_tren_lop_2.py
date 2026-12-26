print("Bài 2. Xác định điều kiện cho vay")
thu_nhap_hang_thang = float(input("Thu nhập hàng tháng của khách hàng : "))
no_hien_tai = input("Có nợ hiện tại không (Yes/No) : ")

if thu_nhap_hang_thang >= 100000000 and no_hien_tai == "No":
    print("Được vay")
else:
    print("Không được vay")