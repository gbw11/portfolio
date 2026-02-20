from collections import deque

n, k = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
r1, c1 = map(int, input().split())
r2, c2 = map(int, input().split())

r1 -= 1
c1 -= 1
r2 -= 1
c2 -= 1

# Please write your code here.

# k개의 벽을 없앤 그리드를 만든다음에
# 그 안에서 dfs를 진행한다.

blocks = []
for y in range(n):
    for x in range(n):
        if grid[y][x] == 1:
            blocks.append((y, x))

visited = [[-1] * n for _ in range(n)]


def in_range(y, x):
    return 0 <= y < n and 0 <= x < n

def dfs(sy, sx):
    q = deque()
    visited[sy][sx] = 0

    q.append((sy, sx))

    while q:
        y, x = q.popleft()
        if y == r2 and x == c2:
            return

        for dy, dx in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
            ny = y + dy
            nx = x + dy
            if in_range(ny, nx) and visited[ny][nx] == -1:
                if grid[ny][nx] == 0:
                    visited[ny][nx] = visited[y][x] + 1
                    q.append((ny, nx))

    return




# path = []
# result = []
# def recur(lev, start):
#     if lev == k:
#         result.append(path)
#         return

#     for i in range(start, k):
#         path.append(i)
#         recur(lev + 1, i + 1)
#         path.pop()

# recur(0, 0)

# for