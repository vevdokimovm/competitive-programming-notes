#!/usr/bin/env python3
"""
A. Стек с защитой от ошибок

Поддерживает команды управления целочисленным стеком с проверкой ошибок.
"""

import sys


class Stack:
	def __init__(self):
		self.data = []

	def push(self, x: int) -> str:
		self.data.append(x)
		return "ok"

	def pop(self) -> str:
		if self.data:
			return str(self.data.pop())
		return "error"

	def back(self) -> str:
		if self.data:
			return str(self.data[-1])
		return "error"

	def size(self) -> str:
		return str(len(self.data))

	def clear(self) -> str:
		self.data.clear()
		return "ok"

	def exit(self) -> str:
		return "bye"


def main():
	stack = Stack()
	for line in sys.stdin:
		command = line.strip()
		if not command:
			continue

		if command == "pop":
			print(stack.pop())
		elif command == "back":
			print(stack.back())
		elif command == "size":
			print(stack.size())
		elif command == "clear":
			print(stack.clear())
		elif command == "exit":
			print(stack.exit())
			break
		elif command.startswith("push "):
			try:
				_, value = command.split()
				print(stack.push(int(value)))
			except ValueError:
				print("error")
		else:
			print("error")


if __name__ == "__main__":
	main()
	