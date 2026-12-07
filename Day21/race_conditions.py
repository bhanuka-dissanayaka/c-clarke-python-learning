import threading
import time
from concurrent.futures.thread import ThreadPoolExecutor


counter = 0

lock = threading.Lock()

def increment():
    global counter
    for i in range(10000):
        time.sleep(0.0000001)
        counter += 1


t1 = threading.Thread(target=increment) # New --> Runnable
t2 = threading.Thread(target=increment)
t3 = threading.Thread(target=increment)

t1.start() # Runnable --> Running
t2.start()
t1.join()
t2.join()


print(counter)