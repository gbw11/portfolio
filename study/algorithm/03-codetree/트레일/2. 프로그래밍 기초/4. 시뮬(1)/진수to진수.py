a, b = map(int, input().split())
n = input()

# Please write your code here.

# n을 a진수에서 10진수로 바꾸기
num = 10
result = []
p = 1
while True:
    if n//num == n:
        break
    
    result.append(n//num * p)
    num *= 10
    p *= a

number = sum(result)

