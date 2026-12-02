import os
from multiprocessing import Process, Lock
print(os.cpu_count())
print(os.getpid())
print(os.getppid())

def speak_task():
    for i in range(10):
        with Lock():
            print(f"这是第{i}次说话")
            print("子进程ID:", os.getpid())
            print("父进程ID:", os.getppid())

def speak_learn():
    for i in range(10):
        with Lock():
            print(f"这是第{i}次学习")
            print("子进程ID:", os.getpid())
            print("父进程ID:", os.getppid())

if __name__ == "__main__":
    p1 = Process(target=speak_task)
    p2 = Process(target=speak_learn)
    p1.start()
    p2.start()
    # p1.join()
    # p2.join()
