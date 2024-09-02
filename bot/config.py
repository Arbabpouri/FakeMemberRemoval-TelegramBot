from telethon import TelegramClient


class Config:
    
    SESSION_NAME = "NovinMemberCheckerBot"
    API_ID = 12345678
    API_HASH = "your_api_hash_here"
    BOT_TOKEN = "123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
    ADMINS = [
        2056493966, 
    ]


bot = TelegramClient(
    session=Config.SESSION_NAME,
    api_id=Config.API_ID,
    api_hash=Config.API_HASH,
).start(
    bot_token=Config.BOT_TOKEN
)
