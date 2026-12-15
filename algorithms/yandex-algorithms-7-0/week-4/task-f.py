import sys
sys.setrecursionlimit(1_000_000)

def main():
	input = sys.stdin.read
	data = input().split()

	n = int(data[0])
	to = [int(x) - 1 for x in data[1:n + 1]]  # ключ от i лежит в to[i]

	visited = [0] * n  # 0 - unvisited, 1 - visiting, 2 - visited
	count = 0

	def dfs(u):
		nonlocal count
		stack = []
		while True:
			if visited[u] == 0:
				visited[u] = 1
				stack.append(u)
				u = to[u]
			elif visited[u] == 1:
				# цикл найден
				count += 1
				break
			else:
				# уже посещён
				break
		# пометить все как завершенные
		for node in stack:
			visited[node] = 2

	for i in range(n):
		if visited[i] == 0:
			dfs(i)

	print(count)


if __name__ == "__main__":
	main()
	