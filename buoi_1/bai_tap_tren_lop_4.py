print("Bai 4. Doanh thu cửa hàng")

b1 = int(input("Số lượng ban đầu loại 1 : "))
b2 = int(input("Số lượng ban đầu loại 2 : "))

c1 = int(input("Giá bán loại 1 : "))
c2 = int(input("Giá bán loại 2 : "))

e1 = int(input("Số lượng còn lại loại 1 : "))
e2 = int(input("Số lượng còn lại loại 2 : "))

print("Báo cáo : ")
print(f"Số mặt hàng loại 1 : {b1}")
print(f"Giá của một b1 : {c1}")
print(f"Số mặt hàng loại 1 còn lại : {e1}")

print(f"Số mặt hàng loại 2 : {b2}")
print(f"Giá của một b2 : {c2}")
print(f"Số mặt hàng loại 2 còn lại : {e2}")

doanh_thu_thuc_te = (b1-e1)*c1 + (b2-e2)*c2
doanh_thu_toi_da = b1*c1 + b2*c2

print(f"Doanh thu thực tế : {doanh_thu_thuc_te}")
print(f"Doanh thu tối đa : {doanh_thu_toi_da}")