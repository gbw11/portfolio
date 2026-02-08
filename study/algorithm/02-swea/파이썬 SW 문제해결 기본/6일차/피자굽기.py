T = int(input())
for tc in range(1, T+1):
    n, m = map(int, input().split()) #n은 화덕 크기, m은 피자크기
    pizza = list(map(int, input().split()))
    pizza_num = [i for i in range(len(pizza))] # 피자의 번호를 저장하기 위한 리스트 생성
    oven = [] 
    for _ in range(n):  # 초기 오븐 상태 만들기
        oven.append((pizza.pop(0), pizza_num.pop(0)))

    while True:
        if len(oven)<=1: #oven에 1개 남으면 정지
            result = oven[0][1] # 오븐의 남은 1개의 피자 순서를 저장
            break

        for i in range(n): # pizza에서 빼서 oven에 넣고 남은양 //2 하는거 구현완료
            if oven[i][0] == 0:
                oven.pop(i)
                if pizza:
                    oven.insert(i, (pizza.pop(0), pizza_num.pop(0)))

            else:
                oven[i][0] //= 2

    print(f'#{tc}', result)        