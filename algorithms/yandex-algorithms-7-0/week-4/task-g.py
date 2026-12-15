import sys
sys.setrecursionlimit(100_000)

class DSU:
	def __init__(self, n):
		self.parent = list(range(n))
		self.rank = [0] * n
		self.components = n

	def find(self, x):
		if self.parent[x] != x:
			self.parent[x] = self.find(self.parent[x])
		return self.parent[x]

	def union(self, x, y):
		xr, yr = self.find(x), self.find(y)
		if xr == yr:
			return False
		if self.rank[xr] < self.rank[yr]:
			self.parent[xr] = yr
		else:
			self.parent[yr] = xr
			if self.rank[xr] == self.rank[yr]:
				self.rank[xr] += 1
		self.components -= 1
		return True


def main():
	input = sys.stdin.read
	data = input().split()
	n = int(data[0])
	m = int(data[1])

	dsu = DSU(n)
	index = 2

	for i in range(m):
		x = int(data[index]) - 1
		y = int(data[index + 1]) - 1
		index += 2
		dsu.union(x, y)
		if dsu.components == 1:
			print(i + 1)
			return

	# Если компоненты так и не стали одной (по условию не должно быть, но на всякий случай)
	print(m)

if __name__ == "__main__":
	main()
	