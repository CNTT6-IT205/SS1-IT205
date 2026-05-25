
print("==================== HỆ THỐNG TIẾP NHẬN BỆNH ÁN ĐIỆN TỬ ====================")
print("Vui lòng nhập đầy đủ các thông tin bắt buộc dưới đây:")

patient_name = input("1. Nhập họ và tên bệnh nhân: ")
medical_record_id = input("2. Nhập mã bệnh án (Ví dụ: BA9901): ")
department = input("3. Nhập khoa/phòng khám chỉ định: ")


print("======================= PHIẾU KHÁM BỆNH ĐIỆN TỬ =======================")
print("[HỆ THỐNG]: Tiếp nhận thông tin thành công! Chi tiết phiếu khám:")
print("-----------------------------------------------------------------------")

print("Bệnh nhân:", patient_name, "- Mã BA:", medical_record_id, "- Chuyển tới:", department)

print("-----------------------------------------------------------------------")