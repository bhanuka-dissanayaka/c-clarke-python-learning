from concurrent.futures.thread import ThreadPoolExecutor

import requests

def call_api(url):
    response = requests.get(url)
    print(response.status_code)

with ThreadPoolExecutor(max_workers=5) as executor:
    api_call = executor.submit(call_api,"https://httpbin.org/delay/5")
    api_call2 = executor.submit(call_api,"https://httpbin.org/delay/3")
    api_call3 = executor.submit(call_api,"https://httpbin.org/delay/1")

