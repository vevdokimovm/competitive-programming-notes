def main():
	x, y = map(int, input().split())
	# По построению g(i, j) = mex({g(i,k), k < j} U {g(k, j), k < i}) для ходов
	# "снять любое количество с одного из двух куч" соотвествует игре Ним с двумя кучами.
	# SG-значение позиции (i, j) в этой игре равно i XOR j.
	print(x ^ y)

	x, c = map(int, input().split())
	# Ищем j такое, что x XOR j = c => j = x XOR c
	print(x ^ c)


if __name__ == "__main__":
	main()