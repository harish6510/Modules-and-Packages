import time

n = int(input("Enter seconds: "))

while n > 0:
    print(n)
    time.sleep(1)
    n -= 1

print("Time is up!")
