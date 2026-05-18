# Hệ thống đang dùng: or
# Đây là nguyên nhân gây lỗi logic.

# Giá trị kiểm thử
# donor_age = 16
# donor_weight = 55
# Thay giá trị: if 16 > 18 or 55 > 50

# 16 > 18  → False
# 55 > 50  → True

# Kết quả:False or True

# => Kết quả cuối cùng True

# Nên hệ thống in => ELIGIBLE
# Dù người hiến máu chưa đủ tuổi.

# Toán tử or
# -Chỉ cần MỘT điều kiện đúng thì toàn bộ biểu thức đúng.
# Toán tử and
# -Bắt buộc TẤT CẢ điều kiện đều đúng thì toàn bộ biểu thức mới đúng.

donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))


if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. THANK YOU FOR YOUR INTEREST.")

    
