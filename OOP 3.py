class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)


stack = Stack()

stack.push(10)
stack.push(20)

print(stack.items)
