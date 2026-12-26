# Làm lại tính năng đăng nhập cơ bản của Facebook
#username_duoc_luu , pass_duoc_luu

username_duoc_luu = "0949521462"
pass_duoc_luu = "Demo12345*"

username = input("Nhập username (SĐT) : ")
password = input("Nhập password: ")

#Nếu username trùng với username được lưu thì "Thành công", ngược lại thì "Thất bại"
if username == username_duoc_luu :
    print("Thành công")
else:
    print("Thất bại")

#And , Or

#Nếu username trùng với username được lưu và password trùng password được lưu thì "Thành công", ngược lại "Thất bại"
if username == username_duoc_luu and password == pass_duoc_luu : 
    print("Thành công")
else:
    print("Thất bại")


#Nếu username trùng với username được lưu và password không trùng password được lưu "Sai password"
#Nếu username không trùng với username được lưu và password trùng password được lưu "Sai username"
if username == username_duoc_luu and password == pass_duoc_luu : 
    print("Thành công")
elif username == username_duoc_luu and password != pass_duoc_luu:
    print("Thất bại, sai password")
elif username != username_duoc_luu and password == pass_duoc_luu:
    print("Thất bại, sai username")
else:
    print("Thất bại, không rõ lý do")