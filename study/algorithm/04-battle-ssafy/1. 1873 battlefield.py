# . : 평지, *:벽돌,  #:강철, -:물
import sys
# sys.stdin = open("input.txt", "r")

sys.stdin = open(r"C:\Users\USER\OneDrive\바탕 화면\git data\first_repo\TEST\배틀싸피대비문제\input2.txt", "r")

def move(y, x, cnt):
    if cnt == len(activate):
        return grid
    act = activate[cnt]
    dy, dx = [-1, 1, 0, 0], [0, 0, -1, 1]
    d = {"U":0, "D":1, "L":2, "R":3, "S":4}
    see = ["^", "v", "<", ">"]
    act = d[act]
    if act == 4:
        # TODO : 포탄쏠때 함수 구현하고 break 걸기
        if grid[y][x] == '^':
            for i in range(y-1, -1, -1):
                if grid[i][x] == "*":
                    grid[i][x] = "."
                    break
                elif grid[i][x] == "#":
                    break
        
        elif grid[y][x] == 'v':
            for i in range(y+1, h):
                if grid[i][x] == "*":
                    grid[i][x] = "."
                    break 
                elif grid[i][x] == "#":
                    break
        
        elif grid[y][x] == '<':
            for j in range(x-1, -1, -1):
                if grid[y][j] == "*":
                    grid[y][j] = "."
                    break
                elif grid[y][j] == "#":
                    break

        elif grid[y][x] == '>':
            for j in range(x+1, w):
                if grid[y][j] == "*":
                    grid[y][j] = "."
                    break
                elif grid[y][j] == "#":
                    break

        return move(y, x, cnt+1)

    
    grid[y][x] = see[act]
    ny = y + dy[act]
    nx = x + dx[act]
    if ny<0 or nx<0 or ny >= h or nx>=w:
        return move(y, x, cnt+1)
    
    elif grid[ny][nx] == ".":
        grid[y][x] = "."
        grid[ny][nx] = see[act]
        return move(ny, nx, cnt+1)
    
    return move(y, x, cnt+1)

t = int(sys.stdin.readline())
for tc in range(1, t+1):
    # h: 높이, w:너비
    h, w = map(int, sys.stdin.readline().split())
    grid = [list(sys.stdin.readline().strip()) for _ in range(h)]
    n = int(sys.stdin.readline())
    activate = sys.stdin.readline().strip()
    
    
    found = False
    for y in range(h):
        for x in range(w):
            if grid[y][x] == "^" or grid[y][x] == "v" or grid[y][x] == ">" or grid[y][x] == "<":
                answer = move(y, x, 0)
                found = True
                break
        if found:
            break
    print(f"#{tc}", end=" ")
    for row in answer:
        print("".join(row))  