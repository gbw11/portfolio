T = int(input())

for tc in range(1, T+1):
    n = int(input())
    trees = list(map(int, input().split()))


    day = 0
    target = max(trees)

    while True:
        # 홀수번째 날이면 +1
        if day%2==1:
            for tree in trees:
                if tree<target-1:
                    tree +=1
                    break

        # 짝수번째 날이면 +2
        else:
            for tree in trees:
                if tree < target-2:
                    tree +=2
                    break
        day += 1

        if sum(trees) >= target*n:
            break

    print(f'#{tc}', day)