import multiprocessing
import concurrent.futures
import requests
import os

url="https://picsum.photos/2000/3000"

def downloadFile(url, name):
    print(f"Started downloading {name}")
    response=requests.get(url, timeout=30)
    os.makedirs("files", exist_ok=True)
    with open(f"files/file{name}.jpg", "wb") as f:
        f.write(response.content)
    print(f"finished downloading {name}")


# if __name__ == "__main__":
#     multiprocessing.freeze_support()  # harmless on non-Windows; helps in some packaged setups
#     process = []
#     for i in range(5):
#         p = multiprocessing.Process(target=downloadFile, args=(url, i))
#         p.start()
#         process.append(p)

#     for p in process:
#         p.join()


if __name__=='__main__':
    multiprocessing.freeze_support()
    with concurrent.futures.ProcessPoolExecutor() as executor:
        l1=[i for i in range(5)]
        l2=[url for i in range(5)]
        results=executor.map(downloadFile, l2, l1)      # l2 and l1 are parameters of download file i.e., url, name
        for r in results:
             print(r)