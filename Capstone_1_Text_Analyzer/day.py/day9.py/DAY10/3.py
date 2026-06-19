stack = [5,3,8,2,9]
l = len(stack)
t = 9
for i in range(l):
    if stack.pop() == t:
        print("found")
        break