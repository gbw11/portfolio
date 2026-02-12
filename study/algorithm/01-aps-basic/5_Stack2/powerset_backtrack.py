def backtrack(a, k, n):  # a 주어진 배열, k 결정할 원소, n 원소 개수
    c = [0] * MAXCANDIDATES #  후보 저장 배열

    if k == n: #모든 원소를 다 결정하면
        process_solution(a, k)  # 답이면 원하는 작업을 한다
    else:
        ncandidates = construct_candidates(a, k, n, c)
        for i in range(ncandidates):
            a[k] = c[i] # k번째 원소를 True or False로 결정
            backtrack(a, k + 1, n)


def construct_candidates(a, k, n, c):  # 후보 추천
    c[0] = True  # 원소의 포함 여부
    c[1] = False
    return 2 # range 안에서 2번 반복시키기 위해


def process_solution(a, k):
    for i in range(k):
        if a[i]:
            print(num[i], end=' ')
    print()


MAXCANDIDATES = 2 # (True/False)
NMAX = 3
a = [0] * NMAX
num = [1, 2, 3]
backtrack(a, 0, 3)
