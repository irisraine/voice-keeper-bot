import nextcord
from nextcord.ext import commands
import logging
import asyncio
import engine.config as config
import engine.messages as messages

client = commands.Bot(command_prefix='!', intents=nextcord.Intents.all(), default_guild_ids=[config.GUILD_ID])
last_channel_id = None


@client.event
async def on_ready():
    logging.info(f'Бот залогинен под именем: {client.user.name}')


@client.event
async def on_voice_state_update(member, before, after):
    global last_channel_id

    if member.id != client.user.id:
        return
    if last_channel_id is None:
        return

    if after.channel is None:
        logging.info(f"Бот был принудительно или аварийно отключен от голосового канала. Переподключаемся...")

    if before.channel is not None and after.channel is None:
        await asyncio.sleep(2)
        channel = client.get_channel(last_channel_id)
        if channel is None:
            logging.error(f"Канал с id {last_channel_id} не найден")
            return

        try:
            await channel.connect()
            logging.info(f"Бот переподключился к \"{channel.name}\"")
        except IndexError:
            logging.info(f"Бот переподключился к \"{channel.name}\"")
            logging.warning(f"Voice handshake warning при подключении, известный баг, считаем соединение успешным")
        except Exception as e:
            logging.error(f"Не удалось переподключить бота: {e}")


@client.slash_command(description="Подключить Хранителя к вашему текущему голосовому каналу")
async def join(interaction: nextcord.Interaction):
    global last_channel_id
    user_channel = interaction.user.voice.channel if interaction.user.voice else None

    if user_channel is None:
        await interaction.response.send_message(**messages.current_voice_channel_absence())
        return

    vc = interaction.guild.voice_client
    if vc is not None and vc.channel is not None:
        return await interaction.response.send_message(**messages.already_connected(vc.channel.id))

    try:
        await user_channel.connect()

    except nextcord.ClientException as e:
        if not interaction.response.is_done():
            await interaction.response.send_message(**messages.connection_error())
            logging.error(f"При попытке подключения возникла ошибка: {e}")

    except IndexError:
        logging.warning(f"Voice handshake warning при подключении, известный баг, считаем соединение успешным")

    last_channel_id = user_channel.id
    if not interaction.response.is_done():
        await interaction.response.send_message(**messages.connection_success(user_channel.id))
    logging.info(f'Подключился к голосовому каналу "{user_channel.name}"')


@client.slash_command(description="Добавить Хранителя в голосовой канал по выбору")
async def custom(
    interaction: nextcord.Interaction,
    channel: nextcord.VoiceChannel
):
    global last_channel_id
    vc = interaction.guild.voice_client

    if vc is not None and vc.channel is not None:
        return await interaction.response.send_message(**messages.already_connected(vc.channel.id))

    try:
        await channel.connect()

    except nextcord.ClientException as e:
        if not interaction.response.is_done():
            await interaction.response.send_message(**messages.connection_error())
            logging.error(f"При попытке подключения возникла ошибка: {e}")

    except IndexError:
        logging.warning(f"Voice handshake warning при подключении, известный баг, считаем соединение успешным")

    last_channel_id = channel.id
    if not interaction.response.is_done():
        await interaction.response.send_message(**messages.connection_success(channel.id))
    logging.info(f'Подключился к голосовому каналу "{channel.name}"')


@client.slash_command(description="Показать текущий статус Хранителя")
async def status(interaction: nextcord.Interaction):
    vc = interaction.guild.voice_client

    if vc is None or vc.channel is None:
        return await interaction.response.send_message(**messages.status_inactive())

    await interaction.response.send_message(**messages.status_active(vc.channel.id))


@client.slash_command(description="Отключить Хранителя от голосового канала")
async def leave(interaction: nextcord.Interaction):
    global last_channel_id
    vc = interaction.guild.voice_client

    if vc is None:
        return await interaction.response.send_message(**messages.already_disconnected())

    await vc.disconnect(force=True)
    last_channel_id = None

    await interaction.response.send_message(**messages.disconnection_success(vc.channel.id))
    logging.info(f'Отключился от голосового канала "{vc.channel.name}"')
