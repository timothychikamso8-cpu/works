from multiprocessing import Pool

def cube(n):
    return n**3

if __name__ == "__main__":
    with Pool(4) as pool:
        p = pool.map(cube,range(1,11))
        print(p)