from math import atan2, degrees, dist, isclose

pivot = (-30, 4)
stops = [(10, -26), (20, 4), (10, 34)]
pin_diameter = 8
clearance = 1
sweep_radius = 50
half_width = pin_diameter / 2 + clearance
inner, outer = sweep_radius - half_width, sweep_radius + half_width

for stop in stops:
    assert isclose(dist(pivot, stop), sweep_radius)
for stop in (stops[0], stops[-1]):
    ray = tuple((coordinate - center) / sweep_radius for coordinate, center in zip(stop, pivot))
    small = tuple(center + inner * direction for center, direction in zip(pivot, ray))
    large = tuple(center + outer * direction for center, direction in zip(pivot, ray))
    assert isclose(dist(small, stop), half_width)
    assert isclose(dist(large, stop), half_width)
    print(f"Stop {stop}, inner {small}, outer {large}")
print(f"Included angle {2 * degrees(atan2(30, 40)):.4f} degrees")
print(f"Radii {inner:g} and {outer:g} mm, width {outer - inner:g} mm")
assert outer - inner == 10
assert 20 + half_width < 65 and 34 + half_width < 45
