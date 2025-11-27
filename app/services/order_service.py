def calculate_discount(price: float, user_type: str) -> float:
    if user_type == "premium":
        return price * 0.8
    elif user_type == "gold":
        return price * 0.7
    return price
