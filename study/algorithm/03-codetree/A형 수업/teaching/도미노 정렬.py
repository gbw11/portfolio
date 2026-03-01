n = int(input())

arr = list(map(int, input().split()))

# 5 1 4 3 2
# 5 1 4 2 3
# 5 1 2 3 4
# 1 2 3 4 5

target = sorted(arr)

case = 0
diff1=arr[0]-1
diff2=n- arr[-1]
if diff1>diff2:
    case=1
else:
    case=2

if case==1:
    # 반드시 뒤로 넣는 경우부터 구현해보자
    ans = 0
    while target != arr:
        for i in range(n):
            if arr[i] == arr[-1] + 1:
                arr.append(arr.pop(i))
                ans +=1
                break


else: # case==2
    # 앞으로 넣는 경우 도 생각

    ans = 0
    while target != arr:
        for i in range(n):
            if arr[i] == arr[0] - 1:
                arr.insert(0, arr.pop(i))
                ans +=1
                break
print(ans)