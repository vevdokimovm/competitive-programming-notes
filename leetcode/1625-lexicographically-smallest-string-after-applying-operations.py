from collections import deque

class Solution:
	def findLexSmallestString(self, s: str, a: int, b: int) -> str:
		def add_a_to_odd_indices(s, a):
			s = list(s)
			for i in range(1, len(s), 2):
				s[i] = str((int(s[i]) + a) % 10)
			return ''.join(s)

		def rotate(s, b):
			return s[-b:] + s[:-b]

		queue = deque([s])
		visited = set([s])
		min_str = s

		while queue:
			current = queue.popleft()

			if current < min_str:
				min_str = current

			next_s = add_a_to_odd_indices(current, a)
			if next_s not in visited:
				visited.add(next_s)
				queue.append(next_s)

			next_s = rotate(current, b)
			if next_s not in visited:
				visited.add(next_s)
				queue.append(next_s)


		return min_str