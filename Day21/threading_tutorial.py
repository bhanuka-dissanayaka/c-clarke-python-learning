import threading
import time
from concurrent.futures.thread import ThreadPoolExecutor


def task(task_name, duration):
    print(f"{task_name} is starting")
    time.sleep(duration)
    print(f"{task_name} is finished")

def worker(task_name, duration):
    print(f"{task_name} is starting")
    time.sleep(duration)
    print(f"{task_name} is finished")
    return f"{task_name} - Result"

t1 = threading.Thread(target=task, args=("Task 01", 20)) # New --> Runnable
t2 = threading.Thread(target=task, args=("Task 02", 20))
t3 = threading.Thread(target=task, args=("Task 03", 20))

# t1.start() # Runnable --> Running
# t2.start()
# t3.start()

with ThreadPoolExecutor(max_workers=5) as executor:
   future1 =  executor.submit(worker, "task 01", 10)
   future2 =  executor.submit(worker, "task 02", 15)
   future3 =  executor.submit(worker, "task 03", 20)

   result1 = future1.result()
   result2 = future2.result()
   result3 = future3.result()
