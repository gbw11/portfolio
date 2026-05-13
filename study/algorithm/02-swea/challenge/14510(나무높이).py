t = int(input())

for tc in range(1, t + 1):

    n = int(input())
    arr = list(map(int, input().split()))

    target = max(arr)

    one = 0   # +1 필요한 횟수
    two = 0   # +2 필요한 횟수

    for h in arr:
        diff = target - h

        two += diff // 2
        one += diff % 2

    day = 0

    while True:

        odd_day = (day + 1) // 2   # 홀수날 개수
        even_day = day // 2        # 짝수날 개수

        # 홀수날 부족하면
        if odd_day < one:
            day += 1
            continue

        # 남는 홀수날을 짝수 작업 분해로 사용 가능
        extra_odd = odd_day - one

        # +2 하나를 +1 두 개로 바꿀 수 있음
        need_even = max(0, two - (extra_odd // 2))

        if even_day >= need_even:
            break

        day += 1

    print(f'#{tc} {day}')