import os
import discord
from dotenv import load_dotenv

load_dotenv()


class MyClient(discord.Client):
    async def on_ready(self):
        print(f"Logged in as {self.user} (ID: {self.user.id})")

    async def on_message(self, message):
        if message.author != self.user:
            return
        if message.content == "ping":
            await message.channel.send("pong")


token = os.environ.get("DISCORD_TOKEN")
if not token:
    raise SystemExit("DISCORD_TOKEN not found. Check your .env file.")

client = MyClient()
client.run(token)
