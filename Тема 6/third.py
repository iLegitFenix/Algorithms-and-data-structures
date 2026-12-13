n, m = map(int, input().split())

matrix = [[False if i != j else True for j in range(n)] for i in range(n)]
for _ in range(m):
    v, u = map(int, input().split())

    matrix[v-1][u-1] = True
    matrix[u-1][v-1] = True

if all(all(row) for row in matrix):
    print('YES')
else:
    print('NO')