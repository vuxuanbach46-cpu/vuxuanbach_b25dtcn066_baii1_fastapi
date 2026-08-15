import bcrypt

password = "Rikkei@123"


def hash_password(password: str) -> str:
    # Tạo salt ngẫu nhiên
    salt = bcrypt.gensalt()
    # Tiền hành băm mật khẩu
    hashed_password = bcrypt.hashpw(password.encode("utf-8"), salt)

    return hashed_password.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode("utf-8"), hashed_password.encode("utf-8")
    )

    # Cách hoạt động của hàm checkpw , khi một mật khẩu đc băm so có : phiên bản bcrypt , cost , salt , mã đã đc băm
    # Khi dùng hàm checkpw thì nó sẽ lấy mã salt cũ và sẽ tiến hành băm theo sát đó khi băm xong thì so sánh kết quả
    
    

hashed_password = hash_password(password)

print("Hash:", hashed_password)
print("Đúng:", verify_password("Rikkei@123", hashed_password))
print("Sai:", verify_password("Rikkei@456", hashed_password))