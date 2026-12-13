n = int(input())
matrix = []
for _ in range(n):
    matrix.append(list(map(int, input().split())))

flag = True
for i in range(n):
    for j in range(n):
        if i == j:
            if matrix[i][j] == 1:
                flag = False
                break
        if matrix[i][j] != matrix[j][i]:
            flag = False
            break

if flag:
    print('YES')
else:
    print('NO')