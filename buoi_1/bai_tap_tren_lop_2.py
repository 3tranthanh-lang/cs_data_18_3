print("Bai 2. Phan tich loi nhuan trong tuong lai")
loi_nhuan_hien_tai = 50000
ty_le_tang_truong = 5
nam = 5
loi_nhuan_tuong_lai = loi_nhuan_hien_tai * (1 + (ty_le_tang_truong)/100)**nam
chenh_lech_loi_nhuan = loi_nhuan_tuong_lai - loi_nhuan_hien_tai

print(f"Lợi nhuận tương lai = {loi_nhuan_tuong_lai}")
print(f"Lợi nhuận tương lai tăng {chenh_lech_loi_nhuan} so với lợi nhuận hiện tại")
