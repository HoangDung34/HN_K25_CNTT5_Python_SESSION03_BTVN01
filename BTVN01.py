'''
1. phân tích lỗi
    1.1.luồng thực thi của chương trình
        luồng thực thi của chương trình từ trên xuống dưới trong câu điều kiện nếu điều kiện trên đúng và thực thi khối lệnh thì bỏ qua điều kiện phía sau
        khi test với heart_rate = 135 thì kiểm tra 135 > 100 true điều kiện đúng và thực thi khối lệnh trong if còn các điều kiện phía sau bị bỏ qua
    1.2.Giải thích khái niệm “luồng thực thi từ trên xuống dưới” của cấu trúc if-elif-else
        trong câu điều kiện, Python kiểm tra các điều kiện theo thứ tự từ trên xuống dưới nếu gặp điều kiện đúng sẽ thực thi khối lệnh trong đó và bỏ qua các câu lệnh phía sau
    1.3. Nguyên nhân sai
        Do thứ tự điều kiện trong câu sai
'''
# 2.sửa lỗi

print(" --- EMERGENCY TRIAGE SYSTEM --- ")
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