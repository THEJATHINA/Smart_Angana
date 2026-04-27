def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    if height_cm <= 0:
        raise ValueError("Height must be greater than 0")
    height_m = height_cm / 100.0
    return round(weight_kg / (height_m ** 2), 2)

def get_bmi_category(bmi: float) -> str:
    if bmi < 18.5:
        return "Underweight"
    elif bmi <= 24.9:
        return "Normal"
    else:
        return "Overweight"

def validate_phone(phone: str) -> bool:
    # Simple validation: length 10-15 and contains only digits/plus
    clean_phone = phone.replace("+", "").replace("-", "").replace(" ", "")
    return clean_phone.isdigit() and 10 <= len(clean_phone) <= 15
