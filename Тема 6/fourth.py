def dfs(start):
    visited[start] = True
    for v in graph[start]:
        if not visited[v]:
            dfs(v)


n, s = map(int, input().split())

matrix = [] * n
for i in range(n):
    matrix.append(input().split())

graph = {i + 1: set() for i in range(n)}
for i in range(n):
    for j in range(n):
        if matrix[i][j] == '1':
            graph[i + 1].add(j + 1)

visited = [False] * (n + 1)

dfs(s)

print(sum(visited))