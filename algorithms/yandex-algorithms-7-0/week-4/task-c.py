import sys
from collections import deque


class Deque:
	def __init__(self):
		self.d = deque()

	def push_front(self, x: int) -> str:
		self.d.appendleft(x)
		return "ok"

	def push_back(self, x: int) -> str:
		self.d.append(x)
		return "ok"

	def pop_front(self) -> str:
		if self.d:
			return str(self.d.popleft())
		return "error"

	def pop_back(self) -> str:
		if self.d:
			return str(self.d.pop())
		return "error"

	def front(self) -> str:
		if self.d:
			return str(self.d[0])
		return "error"

	def back(self) -> str:
		if self.d:
			return str(self.d[-1])
		return "error"

	def size(self) -> str:
		return str(len(self.d))

	def clear(self) -> str:
		self.d.clear()
		return "ok"

	def exit(self) -> str:
		return "bye"


def main():
	dq = Deque()
	for line in sys.stdin:
		command = line.strip()
		if command == "pop_front":
			print(dq.pop_front())
		elif command == "pop_back":
			print(dq.pop_back())
		elif command == "front":
			print(dq.front())
		elif command == "back":
			print(dq.back())
		elif command == "size":
			print(dq.size())
		elif command == "exit":
			print(dq.exit())
			break
		elif command.startswith("push_front "):
			_, x = command.split()
			print(dq.push_front(int(x)))
		elif command.startswith("push_back "):
			_, x = command.split()
			print(dq.push_back(int(x)))
		else:
			print("error")


if __name__ == "__main__":
	main()
	