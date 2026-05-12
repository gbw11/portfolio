t = int(input())

for tc in range(1, t+1):
    # n : 나무의 개수
    n = int(input())
    # tree : 나무들의 키
    tree = list(map(int, input().split()))
    target = max(tree)