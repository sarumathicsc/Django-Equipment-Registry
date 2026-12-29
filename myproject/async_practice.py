#Imports Python's asynchronous programming library.
import asyncio
#Defines an asynchronous function.
async def task_one():
    print("Task One Started")
    #Waits for two seconds without blocking the event loop.
    await asyncio.sleep(2)
    print("Task One Completed")

    
async def task_two():
    print("Task Two Started")
    await asyncio.sleep(2)
    print("Task Two Completed")

#Defines the main asynchronous function.
async def main():
    # 1. Sequential Execution ->approximately 4sec
    #Calls and waits for task_one().
    await task_one()
    await task_two()
    # 2. Concurrent Execution ->approximately 2sec
    #Starts multiple asynchronous tasks.Allows them to make progress concurrently.
    #Waits until all tasks finish.
    await asyncio.gather(
            task_one(),
            task_two()
        )
#Starts the asynchronous program.
asyncio.run(main())
