import sys 
import threading

def main():
	import sys
	data = sys.stdin.read().split()
	it = iter(data)

	n = int(next(it))
	A = list(map(int, (next(it) for _ in range(n))))
	q = int(next(it))

	# Precompute logs
	import math
	LOG = [0] * (n + 1)
	for i in range(2, n + 1):
		LOG[i] = LOG[i // 2] + 1
	K = LOG[n] + 1

	# Build sparse table: st[k][i] = index of max in A[i:i+2^k]
	st = [[0] * n for _ in range(K)]
	# Level 0: interval length 1
	for i in range(n):
		st[0][i] = i

	for k in range(1, K):
		length = 1 << (k - 1)
		row_prev = st[k - 1]
		row = st[k]
		for i in range(n - (1 << k) + 1):
			i1 = row_prev[i]
			i2 = row_prev[i + length]
			# pick the index with larger A[], if tie, any
			if A[i1] >= A[i2]:
				row[i] = i1
			else:
				row[i] = i2
		# trailing entries won't be used

	out = []
	for _ in range(q):
		l = int(next(it)) - 1
		r = int(next(it)) - 1
		length = r - l + 1
		k = LOG[length]
		i1 = st[k][l]
		i2 = st[k][r - (1 << k) + 1]
		if A[i1] >= A[i2]:
			ans = i1 + 1
		else:
			ans = i2 + 1
		out.append(str(ans))

	sys.stdout.write("\n".join(out))


if __name__ == "__main__":
	main()