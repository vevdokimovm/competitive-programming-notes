import sys

class Solution:
	def main(self):
		mode = sys.stdin.readline().strip()
		if mode == 'pack':
			s = sys.stdin.readline().strip()
			packed = self._pack(s)
			# вывести количество байт и сами байты
			sys.stdout.write(f"{len(packed)}\n")
			sys.stdout.write(" ".join(str(b) for b in packed) + "\n")
		else:  # unpack
			# читаем количество байт
			n = int(sys.stdin.readline().strip())
			# читаем n байт
			arr = list(map(int, sys.stdin.readline().split()))
			s = self._unpack(arr)
			sys.stdout.write(s + "\n")

	# ------ Packing ----------
	def _pack(self, s: str) -> list:
		from heapq import heapify, heappush, heappop

		# 1) Считаем частоты символов 
		freq = {}
		for ch in s:
			freq[ch] = freq.get(ch, 0) + 1

		# 2) Строим минимальную кучу для Хаффмана
		# узел: (частота, символ или None, left, right)
		heap = [(f, ch, None, None) for ch, f in freq.items()]
		heapify(heap)
		if len(heap) == 1:
			# единственный символ - создаём фиктивную пару
			f, ch, _, _ = heap[0]
			heap[0] = (f, None, (f, ch, None, None), None)
		while len(heap) > 1:
			f1, ch1, l1, r1 = heappop(heap)
			f2, ch2, l2, r2 = heappop(heap)
			heappush(heap, (f1 + f2, None,
						   (f1, ch1, l1, r1),
						   (f2, ch2, l2, r2)))
		root = heap[0]

		# 3) Рекурсивно собираем коды (битовая последовательность, длина)
		codes = {}
		def dfs(node, bits, length):
			f, ch, left, right = node
			if ch is not None:
				codes[ch] = (bits, length)
			else:
				dfs(left, bits << 1, length+1)
				dfs(right, (bits << 1) | 1, length + 1)
		dfs(root, 0, 0)

		packed = []
		# 4) Заголовок: 4 байта длины, 1 байт числа символов
		L = len(s)
		packed += [(L>>24)&0xFF, (L>>16)&0xFF, (L>>8)&0xFF, L&0xFF]
		M = len(codes)
		packed.append(M)
		# для каждого символа: ASCII, длина кода, байты кода
		for ch, (bits, blen) in codes.items():
			packed.append(ord(ch))
			packed.append(blen)
			bc = (blen+7)//8
			for i in range(bc):
				shift = (bc - 1 - i) * 8
				packed.append((bits>>shift)&0xFF)

			# 5) Тело: битовая конкатенация
			buf = 0
			bl = 0
			for ch in s:
				bits, length = codes[ch]
				buf = (buf<<length)|bits
				bl += length
				while bl >= 8:
					bl -= 8
					packed.append((buf >> bl) & 0xFF)
					buf &= (1 << bl) - 1
			if bl:
				packed.append((buf << (8 - bl)) & 0xFF)

			return packed

	# ----- Unpacking ------
	def _unpack(self, arr: list) -> str:
		idx = 0
		# 1) читаем длину исходной строки
		L = (arr[idx] << 24) | (arr[idx + 1] << 16) | (arr[idx + 2] << 8) | arr[idx + 3]
		idx += 4
		# 2) число уникальных символов
		M = arr[idx]; idx += 1
		code_map = {}
		# 3) читаем M записей (символ, длина, байты)
		for _ in range(M):
			ch = chr(arr[idx]); idx += 1
			blen = arr[idx]; idx += 1
			bc = (blen + 7) // 8
			bits = 0
			for _ in range(bc):
				bits = (bits << 8) | arr[idx]
				idx += 1
			code_map[(bits, blen)] = ch

		# 4) строим декодирующий trie
		trie = {}
		for (bits, blen), ch in code_map.items():
			node = trie
			for k in range(blen - 1, -1, -1):
				b = (bits >> k) & 1
				node = node.setdefault(b, {})
			node['ch'] = ch

		# 5) декодируем биты тела
		res = []
		node = trie
		buf = 0
		bl = 0
		n = len(arr)
		while idx < n:
			buf = (buf << 8) | arr[idx]; idx += 1
			bl += 8
			while bl and len(res) < L:
				bl -= 1
				b = (buf >> bl) & 1
				buf &= (1 << bl) - 1
				node = node[b]
				if 'ch' in node:
					res.append(node['ch'])
					node = trie

			return "".join(res)


if __name__ == '__main__':
	Solution().main()
	