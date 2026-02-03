T = int(input())

def is_num(i):
    return type(arr[i+1])==int and type(arr[i+1])==int

for test_case in range(1,T+1):

    arr1 = [input().split()]
    arr = arr1[::-1]
    valid = True
    for idx, ch in enumerate(arr):
        if ch !='.':
            break
        if ch=='+' and is_num(idx):
            arr.pop(idx)
            arr.insert(idx,int(arr[idx+2])+int(arr[idx+1]))
            arr.pop(idx+1)
            arr.pop(idx+2)
        
        elif ch=='-' and is_num(idx) :
            arr.pop(idx)
            arr.insert(idx, int(arr[idx+2])-int(arr[idx+1]))
            arr.pop(idx+1)
            arr.pop(idx+2)

        elif ch=='*'and is_num(idx) :
            arr.pop(idx)
            arr.insert(idx, int(arr[idx+2])*int(arr[idx+1]))
            arr.pop(idx+1)
            arr.pop(idx+2)

        elif ch=='/'and is_num(idx):
            arr.pop(idx)
            arr.insert(idx,int(arr[idx+2])/int(arr[idx+1]))
            arr.pop(idx+1)
            arr.pop(idx+2)
        
    else:
        print('error')
        valid = False

    if valid:
        print(f"#{test_case}" *arr)
    
