import multiprocessing
import time
t = time.time()
def task1():
    for i in range(3):
        time.sleep(1)
        print(f"First task({time.time()-t}) : {i}")


def task2():
    for i in range(4):
        time.sleep(1)
        print(f"second task({time.time()-t}) : {i}")

if __name__ == "__main__":

    p1 = multiprocessing.Process(target=task1)
    p2 = multiprocessing.Process(target=task2)
  

    p1.start()
    p2.start()
    print("Main process")

    p1.join()
    p2.join()
    print("Task completed")