# phân tích lỗi
# heart_rate = 135 thì theo câu lệnh if-elif-else sẽ chạy từ trên xuống dưới khi gặp điều kiện thỏa mãn mẫy cái dưới sẽ bỏ qua.
# dẫn đến gặp điều kiện > 100 thỏa mãn in ra vàng 
# lỗi thứ tự điều kiện
# sửa lỗi 
print(" -- EMERGENCY TRIAGE SYSTEM --- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")
