T = int(input())
for test_case in range(1, T+1):
  num = int(input())
  N = num//10
  dp = [0]*(N+1)

  dp[1] = 1
  if N>=2:
    dp[2] = 3
  for i in range(3,N+1):
    if i % 2 != 0:
      dp[i] = dp[i-1] + dp[i-2] +1
    else:
      dp[i] = dp[i-1] + dp[i-2]*2

  print(f"#{test_case} {dp[N]}")