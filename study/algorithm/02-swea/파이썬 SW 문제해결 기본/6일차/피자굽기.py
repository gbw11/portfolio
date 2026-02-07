T = int(input())
for tc in range(1, T+1):
    n, m = map(int, input().split()) #n은 화덕 크기, m은 피자크기
    pizza = list(map(int, input().split()))

    oven = []
    for _ in range(n):
        oven.append(pizza.pop(0))

    while True:
        if len(oven)<=1: #oven에 1개 남으면 정지
            break

        for i in range(n): # pizza에서 빼서 oven에 넣고 남은양 //2 하는거 구현완료
            if oven[i] == 0:
                oven.pop(i)
                if pizza:
                    oven.insert(i, pizza.pop(0))

            else:
                oven[i] //= 2

# 피자의 인덱스를 저장해서 그 인덱스+1 출력하는 것만 구현하면된다.
        