def promo_price(total, payment):
    if total >= 500_000 and payment.lower() == "shopeepay":
        return total * 0.9
    return total

def test_promo_logic():
    # Scenario 1 (Positive): Total >= 500,000 and payment is ShopeePay
    assert promo_price(500_000, "ShopeePay") == 450_000
    assert promo_price(600_000, "shopeepay") == 540_000

    # Scenario 2 (Negative): Total < 500,000 and payment is ShopeePay
    assert promo_price(499_999, "ShopeePay") == 499_999
    assert promo_price(100_000, "ShopeePay") == 100_000

    # Scenario 3 (Negative): Total >= 500,000 and payment is not ShopeePay
    assert promo_price(550_000, "OVO") == 550_000
    assert promo_price(500_000, "GoPay") == 500_000

    print("All tests passed successfully!")

if __name__ == "__main__":
    test_promo_logic()
