n, m = map(int, input().split())

d = []
t = []
for _ in range(n):
    direction, time = input().split()
    d.append(direction)
    t.append(int(time))

d2 = []
t2 = []
for _ in range(m):
    direction, time = input().split()
    d2.append(direction)
    t2.append(int(time))

# Please write your code here.

arr1 = [0]
for i in range(n):
    if d[i] == "R":
        for _ in range(t[i]):
            arr1.append(arr1[-1] + 1)
    else:
        for _ in range(t[i]):
            arr1.append(arr1[-1] - 1)
arr2 = [0]
for i in range(m):
    if d2[i] == "R":
        for _ in range(t2[i]):
            arr2.append(arr2[-1] + 1)
    else:
        for _ in range(t2[i]):
            arr2.append(arr2[i-1] - 1)

for i in range(1,len(arr1)):
    if arr1[i]==arr2[i]:
        print(i)
        break

else: print(-1)