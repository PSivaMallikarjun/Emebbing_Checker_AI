from app import compare
assert compare(["red car", "red car"])[0][1] == 1
assert compare(["red", "blue"])[0][1] == 0
assert compare(["", "blue"])[0][1] == 0
