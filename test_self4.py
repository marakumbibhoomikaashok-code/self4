from sel4 import calculate_total

def test_total():
    assert calculate_total(400, 500, 600, 300, 200) == 2000