from collections import deque

n, k = map(int, input().split())

grid = [list(map(int, input().split())) for _ in range(n)]


start_pos= []

max_height = max(max(rows) for rows in grid)

for y in range(n):
    for x in range(n):
        if grid[y][x] == max_height:
            start_pos.append((y, x))


def in_range(y, x):
    return 0 <= y < n and 0 <= x < n

def can_go(y, x, ny, nx):
    if not in_range(ny, nx):
        return False

    if grid[ny][nx] >= grid[y][x]:
        return False
    
    if visited[ny][nx] != -1:
        return False

    return True

def dfs(sy, sx):
    q = deque()
    visited = [[-1]*n for _ in range(n)]
    visited[sy][sx] = 1
    q.append((sy, sx))

    while q:
        y, x = q.popleft()
        for dy, dx in [(0,1), (1,0), (0,-1), (-1,0)]:
            ny = y + dy
            nx = x + dx

            if can_go(y, x, ny, nx):
                visited[ny][nx] = visited[y][x] + 1
                q.append((ny, nx))

    return max(max(rows) for rows in grid)

ans = 0
for sy, sx in start_pos:
    val = dfs(sy, sx)
    if val > ans:
        ans = val

print(ans)