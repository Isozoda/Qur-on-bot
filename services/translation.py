import aiohttp

async def get_translation(surah):

    url = f"https://api.quran.com/api/v4/chapters/{surah}"

    async with aiohttp.ClientSession() as session:

        async with session.get(url) as resp:

            data = await resp.json()

            return data["chapter"]["name_simple"]