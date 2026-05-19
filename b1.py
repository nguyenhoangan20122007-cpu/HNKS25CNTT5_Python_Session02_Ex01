print('-- EMERGENGY TRIAGE SYSTEM ---')
heart_rate = int(input("Enter patient's heart rate (bpm)"))


# hệ thống phân loại ưu tiên 
if heart_rate > 100 and heart_rate <= 120 :
    print('Priority: YELLOW - Abnormal. Monitor closely.')
elif heart_rate > 120 :
    print('Priority: RED - Critical condition! Immediate action required.')
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")


# red bị bỏ qua vì sau if là > 100 thì sau đó heart > 120 nó cũng đc tính là > 100 nên nó vẫn chạy yellow và red sẽ bị bỏ qua 
