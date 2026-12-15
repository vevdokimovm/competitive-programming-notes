import sys


class SegmentTree:
	"""Segment Tree to support range maximum queries with counts of maxima."""

	def __init__(self, data):
		"""
		:param data: List[int] - исходный массив (1-based длина N).
		"""
		self.n = len(data)
		# Размер дерева: ближайшая степень двойки >= n
		size = 1
		while size < self.n:
			size <<= 1
		self.size = size

		# Дерево хранится в массивах длины 2 * size
		self.max_tree = [0] * (2 * size)
		self.count_tree = [0] * (2 * size)
		self._build(data)

	def _build(self, data):
		"""Построение дерева по массиву data."""
		NEG_INF = -10**9
		# Инициализируем листья
		for i in range(self.size):
			if i < self.n:
				value = data[i]
				self.max_tree[self.size + i] = value
				self.count_tree[self.size + i] = 1
			else:
				self.max_tree[self.size + i] = NEG_INF
				self.count_tree[self.size + i] = 0

		# Строим внутренние узлы
		for idx in range(self.size - 1, 0, -1):
			left, right = idx * 2, idx * 2 + 1
			left_max, right_max = self.max_tree[left], self.max_tree[right]
			left_count, right_count = self.count_tree[left], self.count_tree[right]

			if left_max > right_max:
				self.max_tree[idx] = left_max
				self.count_tree[idx] = left_count
			elif right_max > left_max:
				self.max_tree[idx] = right_max
				self.count_tree[idx] = right_count
			else:
				self.max_tree[idx] = left_max
				self.count_tree[idx] = left_count + right_count

	def query(self, left, right):
		"""
		Возвращает (максимум, количество максимумов) на отрезке [left, right],
		где left и right - 0-based индексы исходного массива.
		"""
		NEG_INF = -10**9
		left += self.size
		right += self.size

		cur_max = NEG_INF
		cur_count = 0

		while left <= right:
			if left & 1:
				value = self.max_tree[left]
				count = self.count_tree[left]
				if value > cur_max:
					cur_max, cur_count = value, count
				elif value == cur_max:
					cur_count += count
				left += 1
			if not right & 1:
				value = self.max_tree[right]
				count = self.count_tree[right]
				if value > cur_max:
					cur_max, cur_count = value, count
				elif value == cur_max:
					cur_count += count
				right -= 1
			left //= 2
			right //= 2

		return cur_max, cur_count


def main():
	data = sys.stdin.read().split()
	it = iter(data)

	n = int(next(it))
	array = [int(next(it)) for _ in range(n)]
	k = int(next(it))

	seg_tree = SegmentTree(array)

	out_lines = []
	for _ in range(k):
		l = int(next(it)) - 1  # переводим в 0-based
		r = int(next(it)) - 1
		maximum, count = seg_tree.query(l, r)
		out_lines.append(f"{maximum} {count}")

	sys.stdout.write("\n".join(out_lines))


if __name__ == "__main__":
	main()