# a python doesn't hv built in class , and list can work as stack , deque also work as stack if used accordingly

stk = []

stk.append(10) # push
print(stk[-1]) # peek
print(stk.pop()) # pop
print(not stk) # is_empty