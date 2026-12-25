from threading import Thread,Lock
import time

worker = 0
threads = []
counter = 0
lock = Lock()

def work():
    global counter
    for i in  range(100000):
        with lock:
            temp = counter
            time.sleep(0)
            counter = temp + 1

for player in range(5):
    t = Thread(target = work)
    threads.append(t)

for t in threads:
    t.start()

for t in threads:
    t.join()

print(counter)

