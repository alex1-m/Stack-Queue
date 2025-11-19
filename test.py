from stack import Stack
from queue import Queue

s=Stack()
q=Queue()
print("STACK CHECK")
for i in range(5):
    x=str(input(f"Insert value {i+1}-"))
    s.push(x)
print(f'inserted: {s.items[0]}, {s.items[1]}, {s.items[2]}, {s.items[3]}, {s.items[4]}. {s.size()} values')

s.pop()
s.pop()
s.pop()

print(f'after popping: {s.items[0]}, {s.items[1]}. {s.size()} values. last value: {s.peek()}')


print("QUEUE CHECK")
for i in range(5):
    x=str(input(f"Insert value {i+1}-"))
    q.enqueue(x)
print(f'inserted: {q.items[0]}, {q.items[1]}, {q.items[2]}, {q.items[3]}, {q.items[4]}. {q.size()} values')

q.dequeue()
q.dequeue()

print(f'after popping: {q.items[0]}, {q.items[1]}, {q.items[2]}. {q.size()} values. first value: {q.front()}')