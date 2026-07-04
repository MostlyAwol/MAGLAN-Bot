# MAGLAN-Bot

A Discord bot designed to track user presence and game activity within a Discord guild using an asynchronous SQLite database.

## 🚀 Features

- **Presence Tracking**: Automatically detects when users go online or offline and logs this in the database.
- **Game Management**:
  - `!game <game_name>`: Allows users to declare they are playing a specific game.
  - `!stopgame`: Clears all active game records for the user.
- **Asynchronous Operations**: Built using `asyncio` and `discord.py` for efficient, non-blocking interactions with Discord and the database.
- **Persistent Storage**: Uses `aiosqlite` to maintain a local SQLite database of users and their activities.

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.8+
- A valid Discord Bot Token

### Steps

1. **Clone the repository** (or navigate to the project directory).
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure Environment Variables**:
   The bot requires a `DISCORD_TOKEN` to authenticate with Discord. Set this in your environment:
   ```bash
   export DISCORD_TOKEN="your_discord_bot_token"
   # On Windows (PowerShell):
   $env:DISCORD_TOKEN="your_discord_bot_token"
   ```

## 📖 Usage

To start the bot, run:

```bash
python bot.py
```

### Commands

Once the bot is running, users in the guild can use the following commands:

| Command | Description |
| :--- | :--- |
| `!game <name>` | Sets the user's current game to `<name>`. |
| `!stopgame` | Removes all game entries for the user. |

## 📂 Project Structure

- `bot.py`: The main application logic and Discord client implementation.
- `config.py`: Configuration management and environment variable loading.
- `database.py`: Asynchronous database operations using SQLite.
- `requirements.txt`: List of Python dependencies.
