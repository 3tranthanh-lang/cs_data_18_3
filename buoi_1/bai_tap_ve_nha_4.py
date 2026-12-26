print("Bai 4. Chuyen doi don vi")
k = float(input("Nhap so luong knuts : "))
print(f"Nhập số knut : {k}")

g = k // (17*29)
s = k%(17*29)/29
k = k%29


print(f"{g} galleons, {s} sickles, {k} knuts")