# ============================================================
# BÀI: SỰ CỐ TÍNH THƯỞNG TẾT CHO NHÂN VIÊN
# ============================================================

# ------------------------------------------------------------
# (1) PHÂN TÍCH LỖI
# ------------------------------------------------------------

# Quy định công ty:
# - Chỉ thưởng cho nhân viên có số ngày công > 0
# - Nhân viên có 0 ngày công chỉ nhận cảnh báo
# - Không được gửi thông báo thưởng 0 VNĐ

# Legacy code sai thường có dạng:
#
# for i in range(3):
#     working_days = int(input("Nhập số ngày công: "))
#
#     if working_days == 0:
#         print("CẢNH BÁO: Nhân viên không có ngày công.")
#
#     bonus = working_days * 100000
#     print("Email: Chúc mừng bạn nhận được", bonus, "VNĐ tiền thưởng!")
#
# LỖI LOGIC:
# Khi working_days == 0, chương trình có in cảnh báo.
# Nhưng sau đó nó vẫn chạy tiếp các dòng phía dưới:
#
# bonus = working_days * 100000
# print("Email: Chúc mừng bạn nhận được 0 VNĐ tiền thưởng!")
#
# Nguyên nhân:
# Thiếu lệnh continue trong vòng lặp.
#
# continue dùng để bỏ qua phần code còn lại của vòng lặp hiện tại
# và chuyển sang lần lặp tiếp theo.


# ------------------------------------------------------------
# (2) CODE SỬA ĐÚNG
# ------------------------------------------------------------

employee_count = int(input("Nhập số lượng nhân viên cần tính thưởng: "))

print("\n===== HỆ THỐNG TÍNH THƯỞNG TẾT =====")

for i in range(employee_count):
    print("\nNhân viên thứ", i + 1)

    employee_name = input("Nhập tên nhân viên: ")
    working_days = int(input("Nhập số ngày công: "))

    # Nếu ngày công bằng 0 thì chỉ cảnh báo
    # Sau đó dùng continue để bỏ qua phần tính thưởng
    if working_days == 0:
        print("CẢNH BÁO:", employee_name, "không có ngày công trong tháng.")
        print("Không gửi email thưởng cho nhân viên này.")
        continue

    # Chỉ nhân viên có ngày công > 0 mới chạy tới đoạn này
    bonus = working_days * 100000

    print("Số ngày công:", working_days)
    print("Tiền thưởng:", bonus, "VNĐ")
    print("Email: Chúc mừng", employee_name, "nhận được", bonus, "VNĐ tiền thưởng!")


print("\nHoàn tất quá trình tính thưởng Tết.")


# ------------------------------------------------------------
# TEST CASES
# ------------------------------------------------------------

# Test 1:
# employee_name = An
# working_days = 20
# Kết quả:
# Tiền thưởng: 2000000 VNĐ
# Có gửi email chúc mừng

# Test 2:
# employee_name = Bình
# working_days = 0
# Kết quả:
# CẢNH BÁO: Bình không có ngày công trong tháng.
# Không gửi email thưởng cho nhân viên này.

# Test 3:
# employee_name = Chi
# working_days = 15
# Kết quả:
# Tiền thưởng: 1500000 VNĐ
# Có gửi email chúc mừng