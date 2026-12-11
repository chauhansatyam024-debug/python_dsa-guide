from queue import Queue
from collections import deque

q = Queue(maxsize =5)
q.put(10)
q.put(100)
print(f"{q.get()}") # 10

print(q.qsize(),q.empty())


d = deque()

d.append(10)
d.append(1000)

print(d[0])

d.popleft()

print(len(d),not d)



