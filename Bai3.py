def bmi_calculator():
    try:
        weight = float(input("Nhập cân nặng (kg): "))
        height = float(input("Nhập chiều cao (m): "))
        
        # Tính BMI
        bmi = weight / (height ** 2)
        print(f"Chỉ số BMI của bạn là: {bmi:.1f}")
        
        # Phân loại
        if bmi < 18.5:
            print("Phân loại: Gầy")
        elif 18.5 <= bmi < 25:
            print("Phân loại: Bình thường")
        else:
            print("Phân loại: Thừa cân")
            
    except ValueError:
        print("Lỗi: Bạn phải nhập số liệu dạng số cho cân nặng và chiều cao!")
    except ZeroDivisionError:
        print("Lỗi: Chiều cao không thể bằng 0!")

bmi_calculator()
