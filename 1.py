from turtledemo.penrose import start

print("=== Code Along 1: Basic While Loop ===")

Start = 1
stop = 5
step = 1

current = start

while current < stop:
    print(f"count: {current}")
    current = current + step
print("Loop Finished!")