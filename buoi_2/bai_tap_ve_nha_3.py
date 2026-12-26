print("Bài 3. Tính chi phí sản xuất")
cp_co_dinh = 100000000
cp_bien_doi = 50000

n = int(input("Nhập số lượng sản phẩm : "))
tong_cp =   cp_co_dinh + (n * cp_bien_doi)

giam_gia = "Không"
if tong_cp > 500000000:
    tong_cp = tong_cp * 0.9
    giam_gia = "Có"

print(f"Tổng chi phí = {tong_cp} VND, Trạng thái giảm = {giam_gia} ")