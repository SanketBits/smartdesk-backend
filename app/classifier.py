def classify(text: str) -> str:
    text = text.lower()
    if any(word in text for word in ["salary", "payslip", "leave"]):
        return "HR"
    elif any(word in text for word in ["laptop", "email", "login", "system"]):
        return "IT"
    elif any(word in text for word in ["invoice", "bill", "payment"]):
        return "Finance"
    else:
        return "General"
