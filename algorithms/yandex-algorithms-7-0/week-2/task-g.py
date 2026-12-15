import sys
from typing import List, Optional

class NextGreaterSegTree:
	"""
	Segment Tree supporting:
	  - point update: a[pos] = value
	  - find_first(i, x): minimal k >= i such that a[k] >= x, or -1 if none
	"""

	def __init__(self, data: List[int]):
		self.n = len(data)
		# size = power of two >= n
		size = 1
		while size < self.n:
			size <<= 1
		self.size = size
		self.tree = [0] * (2 * size)
		# build leaves
		for i, v in enumerate(data):
			self.tree[size + i] = v
		# build intervals
		for idx in range(size - 1, 0, -1):
			self.tree[idx] = max(self.tree[idx << 1], self.tree[(idx << 1) | 1])

	def update(self, pos: int, value: int) -> None:
		"""
		Point update: set a[pos] = value
		:param pos: 0-based index
		"""
		idx = self.size + pos
		self.tree[idx] = value
		idx >>= 1
		while idx:
			self.tree[idx] = max(self.tree[idx << 1], self.tree[(idx << 1) | 1])
			idx >>= 1

	def find_first(self, start: int, x: int) -> int:
		"""
		Find minimal k >= start such that a[k] >= x, else return -1.
		:param start: 0-based starting index
		:param x: threshold
		"""
		# inner recursive search
		def _search(idx: int, l: int, r: int) -> Optional[int]:
			if r < start or self.tree[idx] < x:
				return None
			if l == r:
				return l
			mid = (l + r) >> 1
			left = idx << 1
			# try left child
			res = _search(left, l, mid)
			if res is not None:
				return res
			return _search(left | 1, mid + 1, r)

		res = _search(1, 0, self.size - 1)
		# ensure within [start, n-1]
		if res is None or res >= self.n:
			return -1
		return res


def main():
	data = sys.stdin.read().split()
	it = iter(data)
	n = int(next(it))
	arr = [int(next(it)) for _ in range(n)]
	m = int(next(it))

	st = NextGreaterSegTree(arr)
	out = []
	for _ in range(m):
		t = int(next(it))
		i = int(next(it)) - 1  # to 0-based
		x = int(next(it))
		if t == 0:
			# set(i, x)
			st.update(i, x)
		else:
			# get(i, x)
			k = st.find_first(i, x)
			out.append(str(k + 1 if k != -1 else -1))

	sys.stdout.write("\n".join(out))


if __name__ == "__main__":
	main()