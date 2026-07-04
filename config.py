import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
    GUILD_ID = os.getenv("DISCORD_GUILD_ID")
    DATABASE_URL = os.getenv("DATABASE_URL", "database.db")
    PORT = int(os.getenv("PORT", 8000))

    @classmethod
    def validate(cls):
        missing = []
        if not cls.DISCORD_TOKEN:
            missing.append("DISCORD_TOKEN")
        if not cls.GUILD_ID:
            missing.append("DISCORD_GUILD_ID")
        
        if missing:
            raise ValueError(f"Missing required environment variables: {', '.join(missing)}")

