with open("maze.txt", "r") as f:
    maze = [line.strip() for line in f if line.strip()]

rows = len(maze)
total = 0

# Lento de narices, pero funciona :D 
# 13.6 segundos registrados para la respuesta del aod-26
# Se aceptan sugerencias de optimización en PR, no me apetece pensar mucho :P

for r in range(rows):
    cols = len(maze[r])
    for c in range(cols):
        if maze[r][c] != "#":
            continue
        for dr in range(rows):
            for dc in range(1, cols):
                r2, c2 = r + dr, c + dc
                r3, c3 = r2 - dc, c2 + dr
                r4, c4 = r - dc, c + dr
                if (
                    0 <= r2 < rows and 0 <= r3 < rows and 0 <= r4 < rows
                    and 0 <= c2 < len(maze[r2])
                    and 0 <= c3 < len(maze[r3])
                    and 0 <= c4 < len(maze[r4])
                    and maze[r2][c2] == "#"
                    and maze[r3][c3] == "#"
                    and maze[r4][c4] == "#"
                ):
                    total += 1


print(f"Result of AOD Day 3 (2): {total}")