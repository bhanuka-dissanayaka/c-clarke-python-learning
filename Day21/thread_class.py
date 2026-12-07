from threading import Thread
import time

class ExecutorThread(Thread):
    def __init__(self,task_name : str, duration: int):
        super().__init__()
        self.task_name = task_name
        self.duration = duration

    def run(self):
        print(f"{self.task_name} is starting")
        time.sleep(self.duration)
        print(f"{self.task_name} is finished")

task1 = ExecutorThread("task 01", 20)
task2 = ExecutorThread("Task 02", 20)

task1.start()
task2.start()