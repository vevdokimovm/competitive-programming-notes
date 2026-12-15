def main():
	N = int(input().strip())
	# Бинарное представление
	B = bin(N)[2:]
	L = len(B)
	max_val = 0
	# Все циклические сдвиги 
	for k in range(L):
		# k = 0: оригинал; k > 0: берём последние k символов спереди
		rot = B[-k:] + B[:-k] if k else B
		val = int(rot, 2)
		if val > max_val:
			max_val = val
	print(max_val)


if __name__ == "__main__":
	main()