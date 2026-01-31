RED = "\033[91m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RESET = "\033[0m"
def main():
    def process1():
     for i in range(10):
        print(RED + f"Process 1 is running iteration {i}" + RESET)

    def process2():
      for i in range(10):
        print(BLUE + f"Process 2 is running iteration {i}" + RESET)
        
    def process3():
      for i in range(10):
        print(GREEN + f"Process 3 is running iteration {i}" + RESET)
    
    process1()
    process2()  
    process3()
    
if __name__ == "__main__":
    main()