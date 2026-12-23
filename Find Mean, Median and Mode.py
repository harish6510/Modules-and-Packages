import statistics

arr = list(map(int, input("Enter numbers: ").split()))

print("Mean:", statistics.mean(arr))
print("Median:", statistics.median(arr))
print("Mode:", statistics.mode(arr))
