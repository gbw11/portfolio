def dfs(node):
    for i in range(n):
        if graph[node][i] == 1 and not visited[i]:
            visited[i] = True
            dfs(i)
            visited[i] = False

t = int(input())

for tc in range(1, t+1):
    n = int(input())
    graph = [list(map(int, input().split())) for _ in range(n)]
    # 유권자수

    visited = [False]*n
