import asyncio
import time

async def cook(dish,seconds):
    print(f"started cooking,{dish}")
    await asyncio.sleep(seconds)
    print(f"{dish},ready")

async def main():
    start = time.perf_counter()
    result = await asyncio.gather(
        cook("jollof",3),
        cook("chicken",5),
        cook("zobo",2)
    )
    total = time.perf_counter() - start
    print(total)
    return result

asyncio.run(main())