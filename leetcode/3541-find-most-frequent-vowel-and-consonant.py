class Solution:
	def maxFreqSum(self, s: str) -> int:
		d = {}
		vowels = ['a', 'e', 'i', 'o', 'u']

		for char in s:
			if char not in d:
				d[char] = 1
			else:
				d[char] += 1

		max_v = 0
		for char in d:
			if char in vowels:
				max_v = max(max_v, d[char])

		max_c = 0
		for char in d:
			if char not in vowels:
				max_c = max(max_c, d[char])

		return max_v + max_c