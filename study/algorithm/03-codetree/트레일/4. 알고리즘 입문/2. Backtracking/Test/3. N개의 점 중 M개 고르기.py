n, m = map(int, input().split())
points = [tuple(map(int, input().split())) for _ in range(n)]

# Please write your code here.

def get_max_dist():
    dist = float('-inf')
    for i in range(len(path)):
        x1, y1 = path[i]
        for j in range(i + 1, len(path)):
            x2, y2 = path[j]
            dist = max(dist, (x1 - x2)**2 + (y1 - y2)**2)
    return dist


path = []
result = float('inf')
def dfs(lev, start):
    global result

    if lev == m:
        dist = get_max_dist()
        result = min(result, dist)
        return

    for i in range(start, n):
        path.append(points[i])
        dfs(lev + 1, i + 1)
        path.pop()


dfs(0, 0)
print(result)