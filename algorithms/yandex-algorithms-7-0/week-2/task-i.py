import sys
from typing import List

class RangeAddMaxSegTree:
	"""
	Segment Tree with:
	  - range_add(l, r, delta): добавить delta ко всем A[l..r]
	  - range_max(l, r): вернуть максимум на A[l..r]
	Все индексы – 0-based, и оба конца включительно.
	"""

	def __init__(self, data: List[int]):
		self.n = len(data)
		# size = ближайшая степень двойки >= n
		size = 1
		while size < self.n:
			size <<= 1
		self.size = size
		# Два массива длины 2*size: дерево максимумов и ленивые прибавления
		self.tree = [0] * (2 * size)
		self.lazy = [0] * (2 * size)
		# Инициализация листьев
		for i, v in enumerate(data):
			self.tree[size + i] = v
		# Строим внутренние узлы
		for idx in range(size - 1, 0, -1):
			self.tree[idx] = max(self.tree[2*idx], self.tree[2*idx + 1])

	def _apply(self, idx: int, delta: int) -> None:
		"""
		Применить прибавление delta ко всему сегменту в узле idx.
		"""
		self.tree[idx] += delta
		self.lazy[idx] += delta

	def _push(self, idx: int) -> None:
		"""
		Протолкнуть ленивые метки из узла idx его детям.
		"""
		if self.lazy[idx] != 0:
			self._apply(2*idx, self.lazy[idx])
			self._apply(2*idx + 1, self.lazy[idx])
			self.lazy[idx] = 0

	def _update(self, idx: int, left: int, right: int, ql: int, qr: int, delta: int) -> None:
		"""
		Внутренний метод: прибавить delta к отрезку [ql..qr] внутри узла idx, покрывающего [left..right].
		"""
		if ql <= left and right <= qr:
			self._apply(idx, delta)
			return
		if right < ql or qr < left:
			return
		self._push(idx)
		mid = (left + right) // 2
		self._update(2*idx, left, mid, ql, qr, delta)
		self._update(2*idx + 1, mid+1, right, ql, qr, delta)
		self.tree[idx] = max(self.tree[2*idx], self.tree[2*idx + 1])

	def range_add(self, l: int, r: int, delta: int) -> None:
		"""
		Прибавить delta ко всем элементам A[l..r].
		"""
		self._update(1, 0, self.size - 1, l, r, delta)

	def _query(self, idx: int, left: int, right: int, ql: int, qr: int) -> int:
		"""
		Внутренний метод: вернуть максимум на [ql..qr] внутри узла idx, покрывающего [left..right].
		"""
		if ql <= left and right <= qr:
			return self.tree[idx]
		if right < ql or qr < left:
			return -10**18  # меньше любых входных значений
		self._push(idx)
		mid = (left + right) // 2
		left_max = self._query(2*idx, left, mid, ql, qr)
		right_max = self._query(2*idx + 1, mid+1, right, ql, qr)
		return max(left_max, right_max)

	def range_max(self, l: int, r: int) -> int:
		"""
		Вернуть максимум на отрезке A[l..r].
		"""
		return self._query(1, 0, self.size - 1, l, r)


def main():
	input = sys.stdin.readline
	n = int(input())
	arr = list(map(int, input().split()))
	m = int(input())

	seg = RangeAddMaxSegTree(arr)
	out = []

	for _ in range(m):
		parts = input().split()
		if parts[0] == 'a':
			# a l r add
			l = int(parts[1]) - 1
			r = int(parts[2]) - 1
			delta = int(parts[3])
			seg.range_add(l, r, delta)
		else:
			# m l r
			l = int(parts[1]) - 1
			r = int(parts[2]) - 1
			out.append(str(seg.range_max(l, r)))

	sys.stdout.write(" ".join(out))


if __name__ == "__main__":
	main()
	