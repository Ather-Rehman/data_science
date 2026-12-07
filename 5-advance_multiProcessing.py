from concurrent.futures import ProcessPoolExecutor
import time
t = time.time()

def print_number(number):
    time.sleep(1)
    return f"Number({time.time()-t}) : {number}"

numbers = [1,7,8,9,5,43,2,3,4,9,0]
if __name__== "__main__":
    with ProcessPoolExecutor(max_workers=3) as executor:
        results = executor.map(print_number, numbers)

    for r in results:
        print(r) 