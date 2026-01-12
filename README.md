# Voice Keeper Bot

## Description

This Discord bot stays connected to your voice channels to prevent them from becoming inactive. It ensures that 
channels with no active users remain “alive,” keeping your community spaces ready for action at all times. 
Lightweight, reliable, and easy to use.

## Commands

- `/join` — connects the bot to the voice channel the user is currently in.
- `/custom` — connects the bot to a voice channel selected from a list of all existing voice channels.
- `/status` — displays the current status of the bot (connection and activity state).
- `/leave` — disconnects the bot from the voice channel.


## Usage
Please make sure to specify the DISCORD_BOT_TOKEN and GUILD_ID environment variables.
Here is an example:
```
# Bot token
DISCORD_BOT_TOKEN='your-discord-bot-token-here'
# ID of your server
GUILD_ID = 0000000000000000000
```