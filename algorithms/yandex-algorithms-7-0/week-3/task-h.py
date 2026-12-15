import sys

def main():
	input = sys.stdin.readline
	n_line = input().strip()
	if not n_line:
		return
	n = int(n_line)
	# Fenwick 3D: size n+1 on each axis, 1-based
	size = n + 1
	tree = [[[0] * size for _ in range(size)] for __ in range(size)]

	def add(x, y, z, delta):
		xi = x
		while xi < size:
			yi = y
			while yi < size:
				zi = z
				row = tree[xi][yi]
				while zi < size:
					row[zi] += delta
					zi += zi & -zi
				yi += yi & -yi
			xi += xi & -xi

	def prefix_sum(x, y, z):
		res = 0
		xi = x
		while xi > 0:
			yi = y
			while yi > 0:
				zi = z
				row = tree[xi][yi]
				while zi > 0:
					res += row[zi]
					zi -= zi & -zi
				yi -= yi & -yi
			xi -= xi & -xi
		return res

	def range_sum(x1, y1, z1, x2, y2, z2):
		# inclusion-exclusion
		return (
			prefix_sum(x2, y2, z2)
		  - prefix_sum(x1 - 1, y2, z2)
		  - prefix_sum(x2, y1 - 1, z2)
		  - prefix_sum(x2, y2, z1 - 1)
		  + prefix_sum(x1 - 1, y1 - 1, z2)
		  + prefix_sum(x1 - 1, y2, z1 - 1)
		  + prefix_sum(x2, y1 - 1, z1 - 1)
		  - prefix_sum(x1 - 1, y1 - 1, z1 - 1)
		)

	out = []
	while True:
		line = input().split()
		if not line:
			break
		m = int(line[0])
		if m == 1:
			# update: x y z k
			x, y, z, k = map(int, line[1:])
			# convert to 1-based
			add(x + 1, y + 1, z + 1, k)
		elif m == 2:
			# query: x1 y1 z1 x2 y2 z2
			x1, y1, z1, x2, y2, z2 = map(int, line[1:])
			# to 1-based
			res = range_sum(x1+1, y1+1, z1+1, x2+1, y2+1, z2+1)
			out.append(str(res))
		else:  # m == 3
			break

	sys.stdout.write("\n".join(out))

if __name__ == "__main__":
	main()	