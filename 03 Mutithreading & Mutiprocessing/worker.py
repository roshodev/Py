def crunch_number():
    print("Started the count process .... ", flush=True)
    count = 0
    for _ in range(100_000_000):
        count += 1
    print("Finding the count process .... ", flush=True)