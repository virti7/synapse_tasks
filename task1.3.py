
def checkArea(row, col, radius):  #is used to check the area affected by the blast
    half = radius // 2
    destroyed = []

    for i in range(row - half, row + half + 1):
        if i < 0 or i >= n:
            continue
        for j in range(col - half, col + half + 1):
            if j < 0 or j >= n:
                continue
            if grid[i][j] == 1:                    #we are using to store the coordinates of destroyed islands
                destroyed.append([j, n - 1 - i])
    
    return len(destroyed), destroyed

n = int(input("Enter grid size n: "))
m = int(input("Enter blast size m: "))

grid = []
print("Enter the grid row by row (0=water, 1=land):")
for i in range(n):
    row = list(map(int, input().split()))
    grid.append(row)

maxDamage = 0
bestLocation = [-1, -1]
maxDestroyed = []

for i in range(n):  #checking each land cell
    for j in range(n):
        if grid[i][j] == 1:
            damage, destroyedArea = checkArea(i, j, m)
            if damage > maxDamage:
                maxDamage = damage
                maxDestroyed = destroyedArea
                bestLocation = [j, n - 1 - i]

print("\nBest place to drop bomb:", bestLocation)
print("Maximum islands destroyed:", maxDamage)
print("Destroyed islands coordinates:", maxDestroyed)
