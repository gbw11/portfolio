n : 정사각형 행,열
0은 비어있고 1 ~ 9 까지 화약통의 화약량
행, 열 1부터 시작 ==> 값 받으면 -1씩 해주기


배열은 턴마다 아래 => 왼 => 위 => 오른쪽 기울어진다.(=> 빈칸 다 채운다.)

대포알이 총 k번
대포알은 기울어진 방향 반대에 진입 가장 먼저 만나는 화약통 명중
들어오는 행과 열을 선택해서 발사
선택한 줄에 화약통 없으면 대포알은 그대로 통과


대포알 명중시 폭발 + 상하좌우로 화약량 -1 만큼도 함께 제거
제거되는 화약통도 화약량에 따라 연쇄적으로 폭발하며 모든 폭발은 동시 처리

턴 진행순서
1. 기울어진 방향으로 화약통 미끄러짐
2. 대포발 발사되고 연쇄 폭발
3. 1, 2 반복

k번의 대포알을 적절히 배치하여 남은 화약통의 개수를 최소화. 
남은 화약통의 최소 개수는?

k, n = map(int, input().split())
arr = [list(map(int, input().split())) for _ in range(n)]


1. 기울였을 때 화약통 모으는 거 부터 4방향에 관해서 정의 
아래 => 왼 => 위=> 우=

# def rotate():

# 미는거 인덱스로 해서 처리하기 아이디어 필요;
# 아래 밀기 (turn 1)
for x in range(n):
    temp = []
    cnt = 0 # 0의 갯수 세는 변수
    for y in range(n):
        if arr[y][x] == 0:
            cnt +=1
        else:
            temp.append(arr[y][x])

    temp = [0]*cnt + temp #몰아넣은 임시배열 만들고
    for y in range(n):
        arr[y][x] = temp[y]

#왼쪽 밀기 (turn 2)
for y in range(n):
    temp = []
    cnt = 0
    for x in range(n):
        if arr[y][x] == 0:
            cnt += 1
        else:
            temp.append(arr[y][x])

    temp = temp + [0]*cnt
    for x in range(n):
        arr[y][x] = temp[x]

# 위로 밀기(turn 3)
for x in range(n):
    temp = []
    cnt = 0 # 0의 갯수 세는 변수
    for y in range(n):
        if arr[y][x] == 0:
            cnt +=1
        else:
            temp.append(arr[y][x])

    temp = temp + [0]*cnt #몰아넣은 임시배열 만들고
    for y in range(n):
        arr[y][x] = temp[y]

# 오른쪽 밀기(turn 4)
for y in range(n):
    temp = []
    cnt = 0
    for x in range(n):
        if arr[y][x] == 0:
            cnt += 1
        else:
            temp.append(arr[y][x])

    temp = [0]*cnt + temp
    for x in range(n):
        arr[y][x] = temp[x]


# 최솟값 찾을려면
# lev k 이고 branch n 인 재귀함수로 풀이
# 4방향에 포탄 넣는거에 대해서 다 해보기

# 들어온 방향 고려하지 말고 일단 연쇄 반응부터  진행해보기

temps = [[0] * n for _ in range(n)] # 임시배열 생성
def in_range(y, x):
    return 0 <= y < n and 0 <= x < n

dys, dxs = [-1, 0, 1, 0], [0, 1, 0, -1]

for x in range(n):
    for y in range(n):
        if arr[y][x] != 0:
            tmps[y][x] = 1 # 터져야 할 부분에 1 체크
            if arr[y][x] == 1:
                pass # 자기만 터지면 되니깐 더이상의 반복 필요없음
            else:    
                for dy, dx in zip(dys, dxs):
                    for k in range(1, arr[y][x]):
                    ny = y + dy
                    nx = x + dx

                    if not in_range(ny, nx): continue
