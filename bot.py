import discord
import logging
from config import Config
from database import Database



# Setup logging
logging.basicConfig(level=logging.INFO)

class MyClient(discord.Client):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.db = Database()

    async def on_ready(self):
        logging.info("Bot is ready and connected to Discord.")
        await self.db.initialize()

    async def on_presence_change(self, user_id: int, username: str, is_online: bool):
        """Called when a user's presence changes."""
        logging.info(f"Presence change: {username} ({user_id}) -> {'online' if is_online else 'offline'}")
        await self.db.update_presence(user_id, username, is_online)

    async def on_message(self, message):
        """Called when a message is received."""
        if not isinstance(message, discord.Message):
            return

        # Check if it's a command from a user in our guild
        # For simplicity, we assume all messages in the guild are relevant
        user_id = message.author.id
        username = message.author.name
        content = message.content.strip()

        if content.startswith("!game "):
            game_name = content[len("!game "):].strip()
            if game_name:
                logging.info(f"Game command: {username} is playing {game_name}")
                await self.db.update_game(game_name, user_id, "playing")
            else:
                await message.respond("Usage: !game <game_name>")

        elif content == "!stopgame":
            logging.info(f"Stop game command: {username}")
            await self.db.clear_games(user_id)
            await message.respond("Games cleared.")

async def main():
    client = MyClient(token=Config.DISCORD_TOKEN, intents=discord.Intents.all())
    # Note: In a real scenario, you might want to filter by guild/server
    # but for this task we assume the bot is running in the context of the target server.
    
    # We need to start the client and wait for it to be ready
    await client.start(token=Config.DISCORD_TOKEN)

if __name__ == "__main__":
    import asyncio
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
