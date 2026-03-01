n = int(input())

arr = list(map(int, input().split()))

# 5 1 4 3 2
# 5 1 4 2 3
# 5 1 2 3 4
# 1 2 3 4 5

target = sorted(arr)

ans = 0
while target != arr:
    if arr[0]-1 >= n - arr[-1]:
        for i in range(n):
            if arr[i] == arr[-1] + 1:
                arr.append(arr.pop(i))
                ans +=1
                break


    else: 
        for i in range(n):
            if arr[i] == arr[0] - 1:
                arr.insert(0, arr.pop(i))
                ans +=1
                break
print(ans)