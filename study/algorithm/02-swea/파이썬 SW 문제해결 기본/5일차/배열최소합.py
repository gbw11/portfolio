T = int(input())
for tc in range(1, T+1):
    n = int(input())
    arr = [list(map(int, input().split())) for _ in range(n)]

    # 행순회를 통해 각 행 별로 최솟값을 찾고 저장
    value = [] # 인덱스(행)에 (최솟값, 열)을 저장

    for y in range(n):
        minimum = float('inf')
        idx = 0
        for x in range(n):
            if arr[y][x] < minimum:
                minimum = arr[y][x]
                idx = x
        value.append((minimum, x))

    board = [[-1]*n for _ in range(n)]
    cnt = 0
    while True:
        if cnt>=n:
            break

        minimum = float('inf')
        idx = 0
        for i in range(n):    
            if value[i][0]< minimum:
                minimum = value[i][0]
                idx = i
                value[i][0] = float('inf')


        board[idx][value[idx][1]] = value[idx][0] # 최솟값을 위치에 새기고
        board[idx] = 0  # 그 행은 닫아버림
        for i in range(n): # 그 열을 닫아버림
            board[i][idx] = 0
        cnt += 1

    
            

    # 행별로 최솟값을 비교해서 가장 작은 행부터 고정하고
    # 만약 확정된 값이랑 겹치는 열에 위치한다면 그 행에서 그 다음으로 작은 값을 찾아서 확인
    