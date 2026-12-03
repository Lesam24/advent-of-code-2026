with open("maze.txt", "r") as f:
    maze = [line.strip() for line in f if line.strip()]

horizontals = len(maze)
total = 0

for horizontal in range(horizontals):
    vertical = len(maze[horizontal])
    for h in range(vertical):
        if maze[horizontal][h] != "#":
            continue
        for lado in range(1, min(horizontals - horizontal, vertical - h)):
            if (
                maze[horizontal][h + lado] == "#"
                and maze[horizontal + lado][h] == "#"
                and maze[horizontal + lado][h + lado] == "#"
            ):
                total += 1

print(f"Result of AOD Day 3: {total}")