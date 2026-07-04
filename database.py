import aiosqlite
from config import Config

class Database:
    def __init__(self):
        self.db_url = Config.DATABASE_URL

    async def initialize(self):
        """Initialize the database and create tables if they don't exist."""
        async with aiosqlite.connect(self.db_url) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS presence (
                    user_id INTEGER PRIMARY KEY,
                    username TEXT,
                    is_online BOOLEAN,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            await db.execute("""
                CREATE TABLE IF NOT EXISTS games (
                    game_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    game_name TEXT,
                    player_id INTEGER,
                    status TEXT,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (player_id) REFERENCES presence(user_id)
                )
            """)
            await db.commit()

    async def update_presence(self, user_id: int, username: str, is_online: bool):
        """Update or insert user presence."""
        async with aiosqlite.connect(self.db_url) as db:
            await db.execute("""
                INSERT INTO presence (user_id, username, is_online, last_updated)
                VALUES (?, ?, ?, CURRENT_TIMESTAMP)
                ON CONFLICT(user_id) DO UPDATE SET
                    username = excluded.username,
                    is_online = excluded.is_online,
                    last_updated = CURRENT_TIMESTAMP
            """, (user_id, username, is_online))
            await db.commit()

    async def update_game(self, game_name: str, player_id: int, status: str):
        """Update or insert game information."""
        async with aiosqlite.connect(self.db_url) as db:
            # First, check if this user is already playing this game
            await db.execute("""
                INSERT INTO games (game_name, player_id, status, last_updated)
                VALUES (?, ?, ?, CURRENT_TIMESTAMP)
                ON CONFLICT(game_id) DO UPDATE SET
                    status = excluded.status,
                    last_updated = CURRENT_TIMESTAMP
            """, (game_name, player_id, status))
            # Note: This is a simplified implementation. 
            # In a real scenario, we'd need a more robust way to identify unique game instances.
            await db.commit()

    async def get_all_presence(self):
        """Retrieve all presence data."""
        async with aiosqlite.connect(self.db_url) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT * FROM presence") as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]

    async def get_all_games(self):
        """Retrieve all game data."""
        async with aiosqlite.connect(self.db_url) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT * FROM games") as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]

    async def clear_games(self, player_id: int):
        """Remove all games for a specific player."""
        async with aiosqlite.connect(self.db_url) as db:
            await db.execute("DELETE FROM games WHERE player_id = ?", (player_id,))
            await db.commit()

