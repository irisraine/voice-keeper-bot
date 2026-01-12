import nextcord
import engine.config as config


class MessageContainer:
    def __init__(self, title=None, description=None, image_path=None):
        self.__embed = nextcord.Embed(
            title=title,
            description=description,
            colour=nextcord.Colour.from_rgb(*config.BASIC_COLOR_CODE),
        )
        if not image_path:
            image_path = config.SEPARATOR
        image_name = image_path.replace('\\', '/').split('/')[-1]
        image_attachment = f"attachment://{image_name}"
        self.__embed.set_image(url=image_attachment)
        self.__image = nextcord.File(image_path, filename=image_name)

    @property
    def embed(self):
        return self.__embed

    @property
    def image(self):
        return self.__image


def current_voice_channel_absence():
    embed_message = MessageContainer(
        title="⛔️ Подключение невозможно",
        description="Вы не находитесь ни в одном голосовом канале. Присоединитесь к одному из существующих каналов, "
                    "и попробуйте заново.",
        image_path=config.INACTIVE_IMAGE
    )
    return {'embed': embed_message.embed, 'file': embed_message.image}


def already_connected(user_channel_id):
    embed_message = MessageContainer(
        title="🔊 Бот уже подключен",
        description=f"Хранитель может находиться только в одном голосовом канале одновременно. "
                    f"Сейчас он сидит в канале <#{user_channel_id}>.\n"
                    f"Для подключения бота к другому каналу предварительно используйте команду `/leave`.",
        image_path=config.ACTIVE_IMAGE
    )
    return {'embed': embed_message.embed, 'file': embed_message.image}


def already_disconnected():
    embed_message = MessageContainer(
        title="🔈 Бот не подключен",
        description="Хранитель и так не подключён к голосовому каналу, отключаться неоткуда.",
        image_path=config.INACTIVE_IMAGE
    )
    return {'embed': embed_message.embed, 'file': embed_message.image}


def connection_success(user_channel_id):
    embed_message = MessageContainer(
        title="✅ Успешно",
        description=f"Хранитель успешно подключился к голосовому каналу <#{user_channel_id}>, и будет поддерживать "
                    f"его существование даже при отсутствии пользователей в нем.",
        image_path=config.ACTIVE_IMAGE
    )
    return {'embed': embed_message.embed, 'file': embed_message.image}


def disconnection_success(user_channel_id):
    embed_message = MessageContainer(
        title="🔇 Отключен",
        description=f"Хранитель отключился от голосового канала <#{user_channel_id}>, и теперь, "
                    f"если все пользователи его покинут, то пламя его костра потухнет.",
        image_path=config.INACTIVE_IMAGE
    )
    return {'embed': embed_message.embed, 'file': embed_message.image}


def status_inactive():
    embed_message = MessageContainer(
        title="ℹ️ Статус бота",
        description="Хранитель сейчас не подключён ни к одному из голосовых каналов.",
        image_path=config.INACTIVE_IMAGE
    )
    return {'embed': embed_message.embed, 'file': embed_message.image}


def status_active(user_channel_id):
    embed_message = MessageContainer(
        title="ℹ️ Статус бота",
        description=f"Хранитель подключён к голосовому каналу <#{user_channel_id}>.",
        image_path=config.ACTIVE_IMAGE
    )
    return {'embed': embed_message.embed, 'file': embed_message.image}


def connection_error():
    embed_message = MessageContainer(
        title="❌ Ошибка",
        description="Подключиться не удалось.",
    )
    return {'embed': embed_message.embed, 'file': embed_message.image}
