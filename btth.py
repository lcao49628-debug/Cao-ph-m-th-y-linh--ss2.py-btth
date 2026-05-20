from datetime import datetime

print("===== HỆ THỐNG ĐÁNH GIÁ BỆNH NHÂN =====")

patient_name = input("Nhập tên bệnh nhân: ").strip()
birth_year = int(input("Nhập năm sinh (VD: 1990): "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
body_temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
medical_fee = float(input("Nhập chi phí khám (VNĐ): "))


# KIỂM TRA 
current_year = datetime.now().year
if (
    patient_name == ""
    or birth_year < 1900
    or birth_year > current_year
    or sick_days < 0
    or body_temperature < 30
    or body_temperature > 45
    or medical_fee <= 0
):
    print("Dữ liệu không hợp lệ!")

else:
    # TÍNH TOÁN
    patient_age = current_year - birth_year
    surcharge = medical_fee * 0.1
    total_cost = medical_fee + surcharge

    # PHÂN LOẠI SỨC KHỎE
    if body_temperature > 38 and sick_days > 3:
        health_status = "Nguy hiểm"
    elif body_temperature > 38:
        health_status = "Sốt cao"
    elif body_temperature > 37.5:
        health_status = "Sốt nhẹ"
    else:
        health_status = "Bình thường"

    # ĐÁNH GIÁ ƯU TIÊN (NESTED IF)
    
    if health_status == "Nguy hiểm":
        if patient_age > 60:
            priority_level = "Cấp cứu"
        else:
            priority_level = "Ưu tiên cao"
    else:
        priority_level = "Bình thường"

    # ĐÁNH GIÁ MỨC CHI PHÍ 
    cost_level = "Cao" if total_cost > 500000 else "Thấp"

    # KẾT QUẢ

    print("\n===== KẾT QUẢ ĐÁNH GIÁ =====")
    print(f"Tên bệnh nhân: {patient_name}")
    print(f"Tuổi: {patient_age}")
    print(f"Số ngày bị bệnh: {sick_days}")
    print(f"Nhiệt độ cơ thể: {body_temperature}°C")
    print(f"Tình trạng sức khỏe: {health_status}")
    print(f"Mức độ ưu tiên: {priority_level}")
    print(f"Chi phí khám: {medical_fee:,.0f} VNĐ")
    print(f"Phụ phí (10%): {surcharge:,.0f} VNĐ")
    print(f"Tổng chi phí: {total_cost:,.0f} VNĐ")
    print(f"Mức chi phí: {cost_level}")