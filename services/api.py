import aiohttp
from io import BytesIO

BASE_URL = "https://api.quran.com/api/v4"
AUDIO_BASE = "https://verses.quran.com/"


async def get_audio(reciter_id: int, surah: str, surah_name: str):

    try:
        # 🔹 1. гирифтани audio URL
        url = f"{BASE_URL}/chapter_recitations/{reciter_id}/{surah}"

        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:

                if resp.status != 200:
                    print("❌ API error:", resp.status)
                    return None

                data = await resp.json()

                audio_url = data["audio_file"]["audio_url"]

                # 🔥 FIX URL
                if not audio_url.startswith("http"):
                    audio_url = AUDIO_BASE + audio_url

        print("AUDIO URL:", audio_url)

        # 🔹 2. download audio
        async with aiohttp.ClientSession() as session:
            async with session.get(audio_url) as resp:

                if resp.status != 200:
                    print("❌ Download error:", resp.status)
                    return None

                audio_bytes = await resp.read()

                audio_file = BytesIO(audio_bytes)
                audio_file.name = f"{surah_name}.mp3"

                return audio_file

    except Exception as e:
        print("❌ ERROR:", e)
        return None