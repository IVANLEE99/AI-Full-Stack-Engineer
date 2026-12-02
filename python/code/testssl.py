import aiohttp
import asyncio

async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get(
            "https://picsum.photos/seed/landscape/800/600.jpg",
            ssl=False
        ) as response:
            print(response.status)

asyncio.run(main())