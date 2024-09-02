from telethon import TelegramClient
from string import ascii_letters, digits

class Config:
    
    SESSION_NAME = "NovinMemberCheckerBot"
    API_ID = 12345678
    API_HASH = "your_api_hash_here"
    ADMINS = [
        2056493966, 
    ]


PERSIAN_CHARACTERS = [
    'ا', 'ب', 'پ', 'ت', 'ث', 'ج', 'چ', 'ح', 'خ',
    'د', 'ذ', 'ر', 'ز', 'ژ', 'س', 'ش', 'ص', 'ض',
    'ط', 'ظ', 'ع', 'غ', 'ف', 'ق', 'ک', 'گ', 'ل',
    'م', 'ن', 'و', 'ه', 'ی'
]
    
ALL_CHARACTERS = list(ascii_letters) + list(digits) + PERSIAN_CHARACTERS

bot = TelegramClient(
    session=Config.SESSION_NAME,
    api_id=Config.API_ID,
    api_hash=Config.API_HASH,
).start()