import os
from datetime import timedelta
from pathlib import Path

import discord
from dotenv import load_dotenv
from discord.ext import commands

# Load .env
load_dotenv(Path(__file__).parent / ".env")

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")
APPLICATION_ID = os.getenv("APPLICATION_ID")

if not TOKEN:
    raise ValueError("DISCORD_TOKEN not found!")

intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    application_id=int(APPLICATION_ID) if APPLICATION_ID else None,
)

GUILD = discord.Object(id=GUILD_ID) if GUILD_ID else None


def can_use_clear_command(interaction: discord.Interaction) -> bool:
    if interaction.guild is None:
        return False
    return (
        interaction.user.id == interaction.guild.owner_id
        or interaction.user.guild_permissions.administrator
    )


async def delete_all_messages(channel: discord.TextChannel):
    cutoff = discord.utils.utcnow() - timedelta(days=14)
    bulk_batch = []

    async for message in channel.history(limit=None):
        if message.created_at > cutoff:
            bulk_batch.append(message)
            if len(bulk_batch) >= 100:
                await channel.delete_messages(bulk_batch)
                bulk_batch.clear()
        else:
            if bulk_batch:
                await channel.delete_messages(bulk_batch)
                bulk_batch.clear()
            try:
                await message.delete()
            except discord.HTTPException:
                pass

    if bulk_batch:
        await channel.delete_messages(bulk_batch)


@bot.event
async def on_ready():
    print(f"{bot.user} is online!")
    print("GUILD_ID in config:", GUILD_ID)
    print("GUILD object:", GUILD)
    print("Local slash commands:", [c.name for c in bot.tree.walk_commands()])
    try:
        if GUILD is not None:
            synced = await bot.tree.sync(guild=GUILD)
            print(f"Synced {len(synced)} slash commands to guild {GUILD.id}.")
        else:
            synced = await bot.tree.sync()
            print(f"Synced {len(synced)} global slash commands.")
    except Exception as exc:
        print("Failed to sync slash commands:", exc)


@bot.tree.command(
    name="clear",
    description="Delete all messages in a text channel",
    guild=GUILD,
)
@discord.app_commands.describe(channel="The text channel to clear (default: current channel)")
async def clear(
    interaction: discord.Interaction,
    channel: discord.TextChannel | None = None,
):
    if interaction.guild is None:
        await interaction.response.send_message(
            "This command can only be used inside a server.", ephemeral=True
        )
        return

    if not can_use_clear_command(interaction):
        await interaction.response.send_message(
            "Only admins and the server owner can use this command.",
            ephemeral=True,
        )
        return

    if channel is None:
        if isinstance(interaction.channel, discord.TextChannel):
            channel = interaction.channel
        else:
            await interaction.response.send_message(
                "Use this command in a text channel or specify a text channel.",
                ephemeral=True,
            )
            return

    if not isinstance(channel, discord.TextChannel):
        await interaction.response.send_message(
            "I can only clear a regular text channel.", ephemeral=True
        )
        return

    me = interaction.guild.me
    if me is None or not channel.permissions_for(me).manage_messages:
        await interaction.response.send_message(
            "I need Manage Messages permission in this channel to delete messages.",
            ephemeral=True,
        )
        return

    await interaction.response.defer(thinking=True, ephemeral=True)
    await delete_all_messages(channel)
    await interaction.followup.send(
        f"All messages in {channel.mention} were deleted.", ephemeral=True
    )


bot.run(TOKEN)
