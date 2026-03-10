n, m = map(int, input().split())
arr = list(map(int, input().split()))

# Please write your code here.

dp = [float('inf')]*(m+1)


for i in range(1, n+1):
    for j in range(m,-1,-1):
        if j >= arr[i]:
            dp[j] = min(dp[j], dp[j]-arr[i])


print(dp)
print(dp[m])