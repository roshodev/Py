import time
from multiprocessing import Process

def brew_chai2(name):
    print(f"Start of the {name} chai brewing...")
    time.sleep(2)
    print(f"End of the {name} chai brewing.")

if __name__ == "__main__":
    chai_maker = [
        Process(target=brew_chai2, args=(f"Chai Maker #{i + 1}",))
        for i in range(3)
    ]

    for process in chai_maker:
        process.start()

    for process in chai_maker:
        process.join()

    print("All chai is served!")

# one of the outputs is : 
# Start of the Chai Maker #1 chai brewing...
# Start of the Chai Maker #2 chai brewing...
# Start of the Chai Maker #3 chai brewing...
# End of the Chai Maker #2 chai brewing.
# End of the Chai Maker #3 chai brewing.
# End of the Chai Maker #1 chai brewing.
# All chai is served!