with open("program.txt") as f:
    program = "".join(f.read().split())

colores = "roygbv"
contador = [program.count(c) for c in colores]
pos = 0
total = 0

while any(contador):
    for dist in (6, 5, 4, 3, 2, 1):
        next = (pos + dist) % 6
        if contador[next] > 0:
            total += dist + (contador[next] - 1) * 6
            contador[next] = 0
            pos = next
            break

print(f"Result f AOD Day 2 (2): {total}")