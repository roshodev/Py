def crunch_number():
    print("Started the count process .... ", flush=True)
    count = 0
    for _ in range(100_000_000):
        count += 1
    print("Finding the count process .... ", flush=True)

def cpu_heavy():
    print(f"Crunching some numbers  .... ")
    total = 0 
    for i in range(10**9):
        total += i
    print(f"DONE ✅")

def cpu_heavy2(queue, worker_id):
    total = 0
    for i in range(10**7):
        total += i
    queue.put((worker_id, total))


def prepare_chai(queue):
    queue.put("Masala Chai is ready ... ")

def increment(counter):
    for _ in range(100000):
        with counter.get_lock():
            counter.value += 1