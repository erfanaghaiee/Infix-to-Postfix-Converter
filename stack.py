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

