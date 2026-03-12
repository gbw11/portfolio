from collections import deque

# 벽돌의 연쇄작용
def bfs(sy,sx):
    q = deque()
    visited = [[False]*w for _ in range(h)]
    visited[sy][sx] = True
    q.append((sy, sx, grid[sy][sx]))

    while q:
        y, x, dist = q.popleft()

        for dy, dx in [(-1,0),(1,0),(0,1),(0,-1)]:
            for d in range(1, dist):
                ny = y + dy*d
                nx = x + dx*d
                if 0 <= ny < h and 0 <= nx < w:

# 중력 작용함수
def gravity(arr):
    nxt_arr = [[0] * w for _ in range(h)]
    for x in range(w):
        tmp = []
        for y in range(h):
            if arr[y][x] != 0:
                tmp.append(arr[y][x])

        tmp = [0] * (h - len(tmp)) + tmp[:]
        for i in range(h):
            nxt_arr[i][x] = tmp[i]

    return nxt_arr


t = int(input())

for tc in range(1, t+1):
    # n 슈팅 가능 횟수
    n, w, h = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(h)]

