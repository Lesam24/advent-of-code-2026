with open('program.txt', 'r') as f:
	program = "".join(f.read().split())

colores = "roygbv"
pos = 0
total = 0

for i in program:
	paso = (colores.index(i) - pos) % 6 or 6
	total += paso
	pos = colores.index(i)

print(f"Result of AOD day 2: {total}")