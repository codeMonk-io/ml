
import random
def cost(x):
    return (x - 3) ** 2
current = random.randint(-10, 10)

while True:
    left = current - 1
    right = current + 1

    if cost(left) < cost(current):
        current = left
    elif cost(right) < cost(current):
        current = right
    else:
        break

print("Best Solution (x):", current)
print("Minimum Cost:", cost(current))

