import sys
from collections import deque


class Queue:
	def __init__(self):
		self.q = deque()

	def push(self, x: int) -> str:
		self.q.append(x)
		return "ok"

	def pop(self) -> str:
		if self.q:
			return str(self.q.popleft())
		return "error"

	def front(self) -> str:
		if self.q:
			return str(self.q[0])
		return "error"

	def size(self) -> str:
		return str(len(self.q))

	def clear(self) -> str:
		self.q.clear()
		return "ok"

	def exit(self) -> str:
		return "bye"


def main():
	queue = Queue()
	for line in sys.stdin:
		cmd = line.strip()
		if cmd == "pop":
			print(queue.pop())
		elif cmd == "front":
			print(queue.front())
		elif cmd == "size":
			print(queue.size())
		elif cmd == "clear":
			print(queue.clear())
		elif cmd == "exit":
			print(queue.exit())
			break
		elif cmd.startswith("push "):
			try:
				_, val = cmd.split()
				print(queue.push(int(val)))
			except ValueError:
				print("error")
		else:
			print("error")


if __name__ == "__main__":
	main()
	