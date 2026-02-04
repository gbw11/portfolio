T = int(input())
for test_case in range(1,T+1):

    arr = [input().split()]


    for idx, ch in enumerate(arr):
        if ch=='+':
            arr.pop(idx)
            arr.insert(idx,int(arr[idx-2])+int(arr[idx-1]))
            arr.pop(idx-1)
            arr.pop(idx-2)
        
        elif ch=='-' :
            arr.pop(idx)
            arr.insert(idx, int(arr[idx-2])-int(arr[idx-1]))
            arr.pop(idx-1)
            arr.pop(idx-2)

        elif ch=='*' :
            arr.pop(idx)
            arr.insert(idx, int(arr[idx-2])*int(arr[idx-1]))
            arr.pop(idx-1)
            arr.pop(idx-2)

        elif ch=='/':
            arr.pop(idx)
            arr.insert(idx,int(arr[idx-2])/int(arr[idx-1]))
            arr.pop(idx-1)
            arr.pop(idx-2)

    print(f"#{test_case}" *arr)
