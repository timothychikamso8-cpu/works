import asyncio
import aiohttp

urls = [
    "http://example.com",
    "http://example.org",
    "http://example.net",
]

fetches = []

async def fetch(session,url):
    for url in urls:
        fetches.append(url)


async def main():
    role = await asyncio.gather(fetch(urls))
    return role

asyncio.run(main())
