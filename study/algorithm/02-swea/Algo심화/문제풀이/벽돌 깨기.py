from collections import deque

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


t = int(input())

for tc in range(1, t+1):
    # n 슈팅 가능 횟수
    n, w, h = map(int, input().split())
    grid = [list(map(int, input().split())) for _ in range(h)]

