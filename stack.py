# Converting an intermediate format to an extension with stack
class stack:
    def __init__(self):
        self.elements = []
        self.top = -1

    def push(self, obj):
        self.top += 1
        self.elements.append(obj)

    def pop(self):
        element = self.elements.pop(-1)
        self.top -= 1
        return element

    def isEmpty(self):
        return self.top == -1

    def isFull(self, size):
        return self.top == size - 1


def pre(op1, op2):  # op2 -> عملگر بالای پشته

    priority = {"^": 3, "*": 2, "/": 2, "+": 1, "-": 1}
    if op1 == "(":
        return True
    if op2 == "(":
        return True
    if priority[op1] > priority[op2]:
        return True
    return False
