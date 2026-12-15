class Fenwick:
	def __init__(self, n):
		self.n = n
		self.fw = [0] * (n + 1)
	def update(self, i, delta):
		# i: 1-based
		while i <= self.n:
			self.fw[i] += delta
			i += i & -i
	def query(self, i):
		# sum [1..i]
		s = 0
		while i > 0:
			s += self.fw[i]
			i -= i & -i
		return s
	def range_sum(self, l, r):
		return self.query(r) - self.query(l - 1)


def main():
	import sys
	input = sys.stdin.readline

	n, K = map(int, input().split())
	fenw = Fenwick(n)
	# храним текущие значения для вычисления delta
	arr = [0] * (n + 1)

	for _ in range(K):
		parts = input().split()
		if parts[0] == 'A':
			i = int(parts[1])
			x = int(parts[2])
			# вычисляем разницу 
			delta = x - arr[i]
			arr[i] = x
			fenw.update(i, delta)
		else:  # 'Q'
			l = int(parts[1])
			r = int(parts[2])
			res = fenw.range_sum(l, r)
			print(res)


if __name__ == "__main__":
	main()