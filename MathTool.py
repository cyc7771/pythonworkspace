class MathTool:
	pi = 3.14159

	@staticmethod
	def add(a, b):
		return a + b

	@staticmethod
	def multiply(a, b):
		return a * b

	@classmethod
	def circle_area(cls, r):
		return cls.pi * r * r

if __name__ == "__main__":
	print("Add:", MathTool.add(5, 3))
	print("Multiply:", MathTool.multiply(4, 6))
	print("Circle Area:", MathTool.circle_area(2))
