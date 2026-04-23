set_a = set()
set_b = set()

print("Please input set A (type End to end):")
while True:
    item = input()
    if item == "End":
        break
    set_a.add(item)

print("Please input set B (type End to end):")
while True:
    item = input()
    if item == "End":
        break
    set_b.add(item)

intersection_set = set_a.intersection(set_b)

print("Intersection of A and B is", intersection_set)