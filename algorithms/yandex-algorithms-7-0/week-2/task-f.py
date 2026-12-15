import sys
from typing import List

class NextGreater:
	"""
	Поддерживает на массиве:
	  - set(i, x): a[i] = x
	  - get(i, x): найти минимальный k >= i, такой что a[k] >= x (или -1)
	"""

	def __init__(self, arr: List[int]):
		self.n = len(arr)
		# size - степень двойки >= n
		size = 1
		while size < self.n:
			size <<= 1
		self.size = size
		# Итеративное дерево отрезков для max
		self.tree = [0] * (2 * size)
		# заполнить листья
		for i, v in enumerate(arr):
			self.tree[size + i] = v
		# построить внутренние узлы
		for idx in range(size - 1, 0, -1):
			self.tree[idx] = max(self.tree[2 * idx], self.tree[2 * idx + 1])


	def update(self, pos: int, value: int) -> None:
		"""Операция set(pos, value). pos - 0-based."""
		idx = self.size + pos
		self.tree[idx] = value
		idx //= 2
		while idx:
			self.tree[idx] = max(self.tree[2 * idx], self.tree[2 * idx + 1])
			idx //= 2


	def query_max(self, l: int, r: int) -> int:
		"""Вспомогательный range-max запрос по отрезку [l..r], 0-based."""
		res = -10**18
		l += self.size
		r += self.size
		while l <= r:
			if l & 1:
				res = max(res, self.tree[l])
				l += 1
			if not (r & 1):
				res = max(res, self.tree[r])
				r -= 1
			l //= 2
			r //= 2
		return res


	def find_first(self, start: int, x: int) -> int:
		"""
		Выполняет get(start, x): ищет минимальный k >= start, где a[k] >= x.
		Возвращает 0-based индекс или -1, если нет.
		"""
		# быстрый отказ, если на всём [start..n-1] максимум < x
		if start >= self.n or self._query_max(start, self.n - 1) < x:
			return -1
		return self._find(1, 0, self.size - 1, start, x)


	def _find(self, idx: int, l: int, r: int, start: int, x: int) -> int:
		"""
		Рекурсивный поиск в узле idx, покрывающем [l..r].
		Ищем первую позицию >= start с value >= x.
		"""
		if r < start or self.tree[idx] < x:
			return -1
		if l == r:
			return l
		mid = (l + r) // 2
		# сначала пробуем в левом ребёнке
		res = self._find(2 * idx, l, mid, start, x)
		if res != -1:
			return res
		# иначе - в правом
		return self._find(2 * idx + 1, mid + 1, r, start, x)



def main():
	input = sys.stdin.readline
	n, m = map(int, input().split())
	arr = list(map(int, input().split()))
	ds = NextGreater(arr)

	out = []
	for _ in range(m):
		parts = input().split()
		t = int(parts[0])
		i = int(parts[1]) - 1  # to 0-based
		x = int(parts[2])
		if t == 0:
			ds.update(i, x)
		else:
			k = ds.find_first(i, x)
			out.append(str(k + 1 if k != -1 else -1))

	sys.stdout.write("\n".join(out))


if __name__ == "__main__":
	main()