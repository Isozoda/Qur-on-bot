import aiohttp

async def get_tafsir(ayah):

    url = f"https://api.quran.com/api/v4/tafsirs/169/by_ayah/{ayah}"

    async with aiohttp.ClientSession() as session:

        async with session.get(url) as resp:

            data = await resp.json()

            return data["tafsir"]["text"]