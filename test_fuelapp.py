from fuel_app import calculate_fuel_cost
def test_petrol():
    result = calculate_fuel_cost("Petrol", 10, 100)
    assert result["total"] == 1000
def test_diesel():
    result = calculate_fuel_cost("Diesel", 20, 90)
    assert result["total"] == 1800
def test_invalid_fuel():
    try:
        calculate_fuel_cost("CNG", 10, 100)
        assert False
    except ValueError:
        assert True