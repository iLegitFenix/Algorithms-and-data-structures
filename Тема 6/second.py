n = int(input())
matrix = []
for _ in range(n):
    matrix.append(list(map(int, input().split())))

lst = [i + 1 for i in range(n)]
s = []
for i in range(n):
    is_s = True
    for j in range(n):
        if matrix[i][j] != 0:
            is_s = False
            break
    if is_s:
        s.append(i + 1)

    for j in range(n):
        if matrix[i][j] != 0 and (j + 1) in lst:
            lst.remove(j + 1)

print(len(lst))
for el in lst:
    print(el)
print(len(s))
for el in s:
    print(el)