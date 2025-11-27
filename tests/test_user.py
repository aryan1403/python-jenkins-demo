from app.services.order_service import calculate_discount

def test_discount():
    assert calculate_discount(100, "premium") == 80
    assert calculate_discount(100, "gold") == 70
    assert calculate_discount(100, "normal") == 100
