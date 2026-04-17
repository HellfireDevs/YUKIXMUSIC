import os
import asyncio
import importlib
import requests
from dotenv import load_dotenv

# ==========================================
# ☁️ CLOUD ENV INJECTOR (NEX CLOUD ENGINE)
# ==========================================
# Sabse pehle local .env load karte hain
load_dotenv()

APP_NAME = os.getenv("APP_NAME")
BASE_URL = os.getenv("BASE_URL", "https://envapi-nie.vercel.app")

# Agar .env me APP_NAME hai, toh cloud se data mangwao
if APP_NAME:
    print(f"🍃 [NEX CLOUD] APP_NAME '{APP_NAME}' found! Fetching secure .env from Cloud...")
    try:
        response = requests.get(f"{BASE_URL}/api/env/{APP_NAME}", timeout=10)
        
        if response.status_code == 200:
            env_data = response.json().get("data", {}).get("env_data", {})
            
            # Cloud se aayi hui keys ko memory me inject karo
            for key, value in env_data.items():
                os.environ[key] = str(value)
                
            print(f" [NEX CLOUD] Successfully injected {len(env_data)} variables into memory!")
        else:
            print(f"🐛 [NEX CLOUD] Failed to fetch ENV! Status: {response.status_code}. Is APP_NAME correct?")
    except Exception as e:
        print(f"👀 [NEX CLOUD] Network Error: Could not connect to Vercel API! Error: {str(e)}")
else:
    print("⚡ [LOCAL MODE] No APP_NAME found in .env. Running entirely on local variables...")

# ==========================================
# 🤖 TERI ORIGINAL BOT IMPORTS & LOGIC
# ==========================================
# Cloud keys inject hone ke baad hi baaki imports chalne chahiye!
from pyrogram import idle
from pytgcalls.exceptions import NoActiveGroupCall

import config
from YUKIIMUSIC import LOGGER, app, userbot
from YUKIIMUSIC.core.call import YUKII
from YUKIIMUSIC.misc import sudo
from YUKIIMUSIC.plugins import ALL_MODULES
from YUKIIMUSIC.utils.database import get_banned_users, get_gbanned
from config import BANNED_USERS


async def init():
    if (
        not config.STRING1
        and not config.STRING2
        and not config.STRING3
        and not config.STRING4
        and not config.STRING5
    ):
        LOGGER(__name__).error("𝐒𝐭𝐫𝐢𝐧𝐠 𝐒𝐞𝐬𝐬𝐢𝐨𝐧 𝐍𝐨𝐭 𝐅𝐢𝐥𝐥𝐞𝐝, 𝐏𝐥𝐞𝐚𝐬𝐞 𝐅𝐢𝐥𝐥 𝐀 𝐏𝐲𝐫𝐨𝐠𝐫𝐚𝐦 𝐒𝐞𝐬𝐬𝐢𝐨𝐧")
        exit()
    await sudo()
    try:
        users = await get_gbanned()
        for user_id in users:
            BANNED_USERS.add(user_id)
        users = await get_banned_users()
        for user_id in users:
            BANNED_USERS.add(user_id)
    except:
        pass
    await app.start()
    for all_module in ALL_MODULES:
        importlib.import_module("YUKIIMUSIC.plugins" + all_module)
    LOGGER("YUKIIMUSIC.plugins").info("𝐀𝐥𝐥 𝐅𝐞𝐚𝐭𝐮𝐫𝐞𝐬 𝐋𝐨𝐚𝐝𝐞𝐝 𝐁𝐚𝐛𝐲🥳...")
    await userbot.start()
    await YUKII.start()
    try:
        await YUKII.stream_call("https://te.legra.ph/file/29f784eb49d230ab62e9e.mp4")
    except NoActiveGroupCall:
        LOGGER("YUKIIMUSIC").error(
            "𝗣𝗹𝗭 𝗦𝗧𝗔𝗥𝗧 𝗬𝗢𝗨𝗥 𝗟𝗢𝗚 𝗚𝗥𝗢𝗨𝗣 𝗩𝗢𝗜𝗖𝗘𝗖𝗛𝗔𝗧\𝗖𝗛𝗔𝗡𝗡𝗘𝗟\n\n𝗦𝗧𝗥𝗔𝗡𝗚𝗘𝗥 𝗕𝗢𝗧 𝗦𝗧𝗢𝗣........"
        )
        exit()
    except:
        pass
    await YUKII.decorators()
    LOGGER("YUKIIMUSIC").info(
        "╔═════ஜ۩۞۩ஜ════╗\n  ☠︎︎𝗠𝗔𝗗𝗘 𝗕𝗬 𝐒 𝛖 𝐝 ֟፝ᥱ 𝛆 𝛒 </𝟑\n╚═════ஜ۩۞۩ஜ════╝"
    )
    await idle()
    await app.stop()
    await userbot.stop()
    LOGGER("YUKIIMUSIC").info("𝗦𝗧𝗢𝗣 𝐒 𝛖 𝐝 ֟፝ᥱ 𝛆 𝛒 </𝟑 𝗠𝗨𝗦𝗜𝗖🎻 𝗕𝗢𝗧..")


if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(init())
    
