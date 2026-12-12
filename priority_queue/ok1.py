import heapq

# in python min heap by default
miny = []
maxy = []
for i in range(1,10):
    heapq.heappush(miny,i)
    heapq.heappush(maxy,-i) # we can use '-i' to use max heap property , common trick and we can negate - by multpltying with -1

while miny:
    print(heapq.heappop(miny),end = " ")
print("~" * 20)
while maxy:
    print(heapq.heappop(maxy) * -1,end = " ")
