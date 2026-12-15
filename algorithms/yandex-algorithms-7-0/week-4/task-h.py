import sys
sys.setrecursionlimit(200_000)


class DSU:
	def __init__(self, n):
		self.parent = list(range(n))
		self.rank = [0] * n

	def find(self, x):
		if self.parent[x] != x:
			self.parent[x] = self.find(self.parent[x])
		return self.parent[x]

	def union(self, x, y):
		xr, yr = self.find(x), self.find(y)
		if xr == yr:
			return
		if self.rank[xr] < self.rank[yr]:
			self.parent[xr] = yr
		else:
			self.parent[yr] = xr
			if self.rank[xr] == self.rank[yr]:
				self.rank[xr] += 1


def main():
	input = sys.stdin.read
	data = input().split()
	n = int(data[0])
	m = int(data[1])
	k = int(data[2])

	ptr = 3
	edge_set = set()
	for _ in range(m):
		u = int(data[ptr]) - 1
		v = int(data[ptr + 1]) - 1
		ptr += 2
		if u > v:
			u, v = v, u
		edge_set.add((u, v))

	ops = []
	ask_indices = []
	for idx in range(k):
		cmd = data[ptr]
		u = int(data[ptr + 1]) - 1
		v = int(data[ptr + 2]) - 1
		ptr += 3
		if u > v: 
			u, v = v, u
		ops.append((cmd, u, v))
		if cmd == "cut":
			edge_set.discard((u, v))  # удаляем из начального графа
		else:
			ask_indices.append(idx)

	dsu = DSU(n)
	# сначала соединяем оставшиеся рёбра (которые не удалялись)
	for u, v in edge_set:
		dsu.union(u, v)

	result = []
	for cmd, u, v in reversed(ops):
		if cmd == "ask":
			result.append("YES" if dsu.find(u) == dsu.find(v) else "NO")
		else:  # это был cut, в обратном порядке это union
			dsu.union(u, v)

	# Ответы нужно развернуть обратно, т.к. мы проходили в обратном порядке
	print("\n".join(reversed(result)))


if __name__ == "__main__":
	main()
	