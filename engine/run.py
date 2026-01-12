import os
import logging.config
from engine.bot import client
import engine.config as config


def run_discord_bot():
    if not os.path.exists("logs"):
        os.makedirs("logs")
    logging.config.dictConfig(config.LOGGING_SETTINGS)
    client.run(config.DISCORD_BOT_TOKEN)
