from multiprocessing import Process,Value


def add(counter):
    for i in range(1000):
        counter.value += 1

if __name__ == "__main__":
    counter = Value("i",0)

    ps = []

    for i in range(4):
        p = Process(target = add,args =(counter,))
        ps.append(p)
        with counter.getlock():
            counter += 1

    for p in ps:
        p.start()
    for p in ps:
        p.join()

print(counter.value)
