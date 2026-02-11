n, k = map(int, input().split())
arr = list(map(int, input().split()))

# Please write your code here.

result = float('inf')

for minimum in  range(min(arr)-k, max(arr)+1):  # arr의 모든 요소들을 미니멈이라고 가정
    maximum = minimum + k
    new_arr = arr[:] # 바꾼 결과 만들 새로운 리스트 설정

    for i in range(n): #새로운 리스트 변경
        if new_arr[i] < minimum: 
            new_arr[i] = minimum

        elif new_arr[i] > maximum:
            new_arr[i] = maximum            

    cnt = 0
    for x, y in zip(arr,new_arr): #새로운 리스트와 원래 리스트 비교하며 가격 추가
        cnt += abs(x-y)

    result = min(cnt, result)

print(result)