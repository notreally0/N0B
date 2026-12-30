# NOt Ordinary Bot (N0B)

**N0B — NOt Ordinary Bot** is a Discord moderation bot built with Python and `discord.py`. It currently provides an administrative slash command that allows server administrators to clear messages from a selected text channel.

The project is designed to be simple, lightweight, and easy to configure.

## Features

- **Bulk Message Deletion:** Delete all messages in a selected text channel using `/clear`.
- **Admin-Only Access:** Only server administrators and the server owner can execute the command.
- **Channel Selection:** Clear the current channel or specify another text channel.
- **Permission Checking:** Checks whether the bot has the required `Manage Messages` permission.
- **Automatic Slash Command Sync:** Synchronizes commands with your Discord server when a Guild ID is configured.
- **Secure Configuration:** Uses environment variables stored in a local `.env` file.

## Requirements

- Python 3.10 or newer
- A Discord account
- A Discord application and bot
- Required Python libraries

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/N0B.git
cd N0B
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux / macOS**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install discord.py python-dotenv
```

Alternatively, install dependencies using a `requirements.txt` file if one is included.

## Environment Configuration (.env)

N0B uses a `.env` file to store sensitive configuration values.

Instead of writing credentials directly into the Python source code, the bot loads them from environment variables using `python-dotenv`.

### 1. Create the `.env` file

Create a file named exactly:

```text
.env
```

Place it in the same directory as `N0B.py`.

### 2. Add your configuration

Open `.env` and add:

```env
DISCORD_TOKEN=your_bot_token_here
GUILD_ID=your_server_id_here
APPLICATION_ID=your_application_id_here
```

### Environment Variables Explained

| Variable | Description | Required |
|---|---|---|
| `DISCORD_TOKEN` | Authentication token used to log in to Discord. | Yes |
| `GUILD_ID` | ID of your Discord server. Used for server-specific slash command synchronization. | No |
| `APPLICATION_ID` | ID of your Discord application. | No |

**Important:**

- Never share your Discord bot token.
- Never upload your `.env` file to GitHub.
- Do not paste your token into screenshots, public repositories, or messages.
- If your token is exposed, regenerate it through the Discord Developer Portal.

### 3. Add `.env` to `.gitignore`

Create a file named:

```text
.gitignore
```

Add the following:

```gitignore
# Environment variables and secrets
.env
.env.*

# Python cache
__pycache__/
*.py[cod]

# Virtual environment
.venv/
venv/

# IDE settings
.vscode/
.idea/
```

This prevents Git from tracking your local environment configuration and other unnecessary files.

**Note:** If `.env` was already committed, adding it to `.gitignore` does not remove it from Git history. You must also remove it from tracking and deal with any exposed credentials.

## Running the Bot

Once dependencies and environment variables are configured, start the bot with:

```bash
python N0B.py
```

If everything is configured correctly, the terminal should display a message indicating that the bot is online.

## Commands

### `/clear`

Deletes all messages from a selected text channel.

**Usage:**

```text
/clear
```

Clears the current text channel.

```text
/clear channel:#general
```

Clears the specified text channel.

**Permissions:**

- Only the server owner and administrators can use this command.
- The bot must have the `Manage Messages` permission in the target channel.

**How message deletion works:**

Discord's bulk deletion API does not support bulk deletion of messages older than 14 days. N0B handles this by deleting newer messages in batches and attempting to delete older messages individually.

**Warning:** This command is destructive. Messages deleted by the bot cannot normally be recovered. Double-check the selected channel before executing it.

## Discord Bot Setup

To create and configure your bot:

1. Visit the [Discord Developer Portal](https://discord.com/developers/applications).
2. Create a new application.
3. Open the **Bot** section and create your bot.
4. Copy its bot token and place it in your `.env` file as `DISCORD_TOKEN`.
5. Copy your Application ID from the General Information section.
6. Enable the required bot permissions.
7. Generate an OAuth2 installation link with the appropriate bot and application command scopes.
8. Invite the bot to your Discord server.

Make sure the bot has permission to view channels, read message history, and manage messages.

## Project Structure

```text
N0B/
│
├── N0B.py           # Main bot application
├── .env             # Private configuration (not committed)
├── .gitignore       # Files excluded from Git
├── README.md        # Project documentation
└── requirements.txt # Python dependencies (optional)
```

## Dependencies

- [discord.py](https://discordpy.readthedocs.io/) — Discord API wrapper for Python.
- [python-dotenv](https://pypi.org/project/python-dotenv/) — Loads environment variables from `.env`.

## Security

Security is important, especially when working with Discord bot credentials.

- Keep your `.env` file private.
- Never hardcode your bot token.
- Use `.gitignore` to prevent accidental credential commits.
- Regenerate exposed tokens immediately.
- Give the bot only the permissions it actually needs.

## Future Development

N0B is a work in progress. Additional moderation and utility features may be introduced in future updates.

## License

No license has currently been specified for this project. Add a `LICENSE` file if you intend to define how others may use, modify, or distribute the source code.

---

**NOt Ordinary Bot — N0B**

*Not just another bot.*