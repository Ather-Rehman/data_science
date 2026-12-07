import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
t = time.time()

# def print_number(number):
#     time.sleep(1)
#     return f"Number({time.time()-t}) : {number}"

# numbers = [1,7,8,9,5,43,2,3,4,9,0]

# with ThreadPoolExecutor(max_workers=3) as executor:
#     results = executor.map(print_number, numbers)

# for r in results:
#     print(r) 




def fetch_data(url):
    response = requests.get(url, timeout=10)
    return response.json()

urls = [
    "https://jsonplaceholder.typicode.com/users",
    "https://jsonplaceholder.typicode.com/posts",
    "https://jsonplaceholder.typicode.com/comments"
]

with ThreadPoolExecutor(max_workers=3) as executor:

    futures = [executor.submit(fetch_data, url) for url in urls]

    for future in as_completed(futures):
        try:
            data = future.result()
            print(data)

        except Exception as e:
            print("Error:", e)

# print(f"TIME : {time.time()-t}")