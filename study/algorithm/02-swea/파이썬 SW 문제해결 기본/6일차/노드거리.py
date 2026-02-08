T = int(input())

for tc in range(1, T+1):
    v, e = map(int, input().split()) # v 노드, e 간선
    arr = []
    for _ in range(e):
        arr.append(list(map(int, input().split())))


        깃허브 잔디 확인용