print("Bài 4. Phân bổ ngân sách đầu tư")
B1 = float(input("Nhập ngân sách đầu tư : "))
A = float(input("Nhập chi phí dự án A : "))
B = float(input("Nhập chi phí dự án B : "))
C = float(input("Nhập chi phí dự án C : "))

if A > 50000000:
    tien_A = B1 * 0.4
else:
    tien_A = 0

if B > 30000000:
    tien_B = B1 * 0.3
else:
    tien_B = 0

tien_C = B1 - tien_A - tien_B

print(f"Tiền phân bổ cho A = {tien_A} VND, B = {tien_B} VND, C = {tien_C} VND")    
        