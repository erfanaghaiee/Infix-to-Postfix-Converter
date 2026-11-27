# Convert infix expression to postfix expression
import re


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
    if op1 == "^" and op2 == "^":
        return True
    return priority[op1] > priority[op2]


expression = input("Enter your Infix Expression: ")
tokens = re.findall(r"\d+|[a-zA-Z]+|[()+*/^-]", expression)
ops = stack()
opts = stack()

operators = ["*", "+", "^", "-", "/"]


def convert():
    for i in tokens:

        if i == " ":
            continue

        # پرانتز باز
        if i == "(":
            opts.push(i)

        # پرانتز بسته
        elif i == ")":

            while opts.top != -1 and opts.elements[opts.top] != "(":

                opt = opts.pop()
                op2 = ops.pop()
                op1 = ops.pop()

                ops.push(f"{op1} {op2} {opt}")

            if opts.top == -1:
                raise ValueError("Unmatched parentheses")

            opts.pop()  # حذف پرانتز باز

        # عملگر
        elif i in operators:

            while opts.top != -1 and not pre(i, opts.elements[opts.top]):

                opt = opts.pop()
                op2 = ops.pop()
                op1 = ops.pop()

                ops.push(f"{op1} {op2} {opt}")

            opts.push(i)

        # عملوند
        else:
            ops.push(i)

    # تخلیه باقی‌مانده عملگرها
    while opts.top != -1:

        opt = opts.pop()

        if opt == "(":
            raise ValueError("Unmatched parentheses")

        op2 = ops.pop()
        op1 = ops.pop()

        ops.push(f"{op1} {op2} {opt}")

    if ops.top != 0:
        raise ValueError("Invalid expression")

    return ops.pop()


operations = {
    "+": lambda x, y: x + y,
    "-": lambda x, y: x - y,
    "*": lambda x, y: x * y,
    "/": lambda x, y: x / y,
    "^": lambda x, y: x**y,
}

try:
    postfix_form = convert()
    print("Postfix:", postfix_form)
    postfix_stack = stack()
    postfix_tokens = postfix_form.split()
    for i in postfix_tokens:
        if i not in operations:
            postfix_stack.push(float(i))
        else:
            op2 = postfix_stack.pop()
            op1 = postfix_stack.pop()
            postfix_stack.push(operations[i](op1, op2))

    if postfix_stack.top != 0:
        raise ValueError("Invalid postfix expression")

    result = postfix_stack.pop()
    print("result :", result)
except (ValueError, IndexError, ZeroDivisionError):
    print("the postfix expression cannot be evaluated")
