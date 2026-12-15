import sys

def main():
	input = sys.stdin.read
	data = input().split()

	n = int(data[0])
	total = 0
	top = [0] * (n + 1)  # top[i] - указатель на верхушку стека для снеговика i
	value = [0] * (n + 1)  # масса вершины 
	prev = [0] * (n + 1)  # ссылка на предыдущую вершину
	mass = [0] * (n + 1)  # суммарная масса снеговика

	p = 1
	for i in range(1, n + 1):
		t = int(data[p])
		m = int(data[p + 1])
		p += 2

		if m == 0:
			top[i] = prev[top[t]]  # удаляем верхний шар
			mass[i] = mass[t] - value[top[t]]
		else:
			top[i] = i  # текущая вершина - это i
			value[i] = m
			prev[i] = top[t]
			mass[i] = mass[t] + m

		total += mass[i]

	print(total)

if __name__ == "__main__":
	main()
	