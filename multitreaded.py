import threading

RED = "\033[91m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RESET = "\033[0m"

def process1():
    for i in range(10):        
        print(f"{RED}Process 1 is running iteration {i}{RESET}")

def process2():
    for i in range(10):
        print(f"{BLUE}Process 2 is running iteration {i}{RESET}")

def process3():
    for i in range(10):
        print(f"{GREEN}Process 3 is running iteration {i}{RESET}")

def main():
    t1 = threading.Thread(target=process1, name="P1")
    t2 = threading.Thread(target=process2, name="P2")
    t3 = threading.Thread(target=process3, name="P3")

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    print("All threads finished")

if __name__ == "__main__":
    main()
