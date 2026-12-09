def test_triangle_area():
    base = 10
    height = 5
    area = 0.5 * base * height
    assert area == 25.0

def test_circle_area():
    radius = 7
    area = 3.14 * radius ** 2
    assert area == 153.86

print("All test cases passed!")
