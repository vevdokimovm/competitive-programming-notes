import sys

def encode_hamming(x: str) -> str:
	n = len(x)
	# Считаем, сколько проверочных бит r нужно
	r = 1
	while (n + r + 1) > (1 << r):
		r += 1
	m = n + r

	# создаём массив у длины m (1-based для удобства, 0-й индекс не используем)
	y = ['?'] * (m + 1)

	# Заполняем данные: позиции, не являющиеся степенями двойки
	j = 0
	for pos in range(1, m + 1):
		if pos & (pos - 1):  # не степень двойки
			y[pos] = x[j]
			j += 1

	# Вычисляем каждый проверочный бит
	for k in range(r):
		p = 1 << k  # позиция проверочного бита
		parity = 0
		# идём по всем позициям, в которых k-й бит индекса равен 1
		i = p
		while i <= m:
			# берём блок длины p
			for t in range(i, min(i + p, m + 1)):
				if y[t] == '1':
					parity ^= 1
			i += 2 * p
		y[p] = '1' if parity else '0'

	# возвращаем y без нулевого индекса
	return "".join(y[1:])

def decode_hamming(z: str) -> str:
	m = len(z)
	# подсчитываем r как количество степеней двойки <= m
	r = 0
	while (1 << (r + 1)) <= m:
		r += 1

	# приводим к 1-based
	y = ['?'] + list(z)

	# находим позицию ошибки 
	error_pos = 0
	for k in range(r):
		p = 1 << k
		parity = 0
		i = p
		while i <= m:
			for t in range(i, min(i + p, m + 1)):
				if y[t] == '1':
					parity ^= 1
			i += 2 * p
		if parity:
			error_pos |= p

	# если позиция ошибки != 0, исправляем бит
	if 1 <= error_pos <= m:
		y[error_pos] = '0' if y[error_pos] == '1' else '1'

	# собираем исходные данные: позиции, не являющиеся степенью двойки
	res = []
	for pos in range(1, m + 1):
		if pos & (pos - 1):
			res.append(y[pos])
	return "".join(res)


def main():
	data = sys.stdin.read().split()
	mode = data[0]
	if mode == '1':
		x = data[1].strip()
		print(encode_hamming(x))
	else:
		z = data[1].strip()
		print(decode_hamming(z))


if __name__ == "__main__":
	main()

	