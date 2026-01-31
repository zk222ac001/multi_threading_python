import asyncio

RED = "\033[91m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RESET = "\033[0m"

async def process1():
    for i in range(10):
        print(f"{RED}Process 1 is running iteration {i}{RESET}")
        await asyncio.sleep(0)   # allow other tasks to run

async def process2():
    for i in range(10):
        print(f"{BLUE}Process 2 is running iteration {i}{RESET}")
        await asyncio.sleep(0)

async def process3():
    for i in range(10):
        print(f"{GREEN}Process 3 is running iteration {i}{RESET}")
        await asyncio.sleep(0)

async def main():
    await asyncio.gather(
        process1(),
        process2(),
        process3()
    )
    print("All async tasks finished")

if __name__ == "__main__":
    asyncio.run(main())
