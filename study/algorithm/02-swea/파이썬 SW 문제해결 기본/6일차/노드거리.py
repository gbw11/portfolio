T = int(input())

for tc in range(1, T+1):
    v, e = map(int, input().split()) # v 노드, e 간선
    node = {}
    for i in range(v):
        node[i] = []

    for _ in range(e):
        a, b = map(int, input().split())
        node[a], node[b] = b, a
        
    s, g = map(int, input().split())

    