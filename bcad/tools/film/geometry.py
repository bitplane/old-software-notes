"""Check the millimeter dimensions used in the film."""
wall, plate, rail_near, rail_far = 45, 55, 115, 160
ledge, rail_top = 90, 144
stop_back, stop_top = 103, 104
lip_inside, lip_outside, lip_top = 184, 196, 127
hand_allowance = 55
hole_lower, hole_upper, radius = 64, 152, 5
assert rail_near - wall == 70
assert plate - wall == 10
assert rail_near - plate == 60
assert rail_near - plate - hand_allowance == 5
assert rail_far - rail_near == 45
assert rail_top - ledge == 54
assert (rail_near - stop_back, stop_top - ledge) == (12, 14)
assert lip_inside - rail_far == 24
assert lip_top - ledge == 37
assert lip_outside - wall == 151
assert (350 - 270, 172 - 48) == (80, 124)
assert (hole_upper - hole_lower, 2 * radius) == (88, 10)
assert hole_lower + 10 < 78 < 90 < hole_upper - 10
assert hole_lower - 48 == 16 and 172 - hole_upper == 20
