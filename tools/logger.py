import logging


def get_logger(name: str) -> logging.Logger:
    """
    Функция создаёт и настраивает логгер.

    :param name: Имя логгера, обычно совпадает с назначением модуля.
    :return: Настроенный логгер.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Если обработчик уже есть, второй не нужен: сообщения задвоятся
    if not logger.hasHandlers():
        handler = logging.StreamHandler()
        handler.setLevel(logging.DEBUG)

        formatter = logging.Formatter(
            "%(asctime)s | %(name)s | %(levelname)s | %(message)s"
        )
        handler.setFormatter(formatter)

        logger.addHandler(handler)
        # Locust настраивает корневой логгер после загрузки сценария.
        # Не передаём ему сообщения, иначе он выведет их второй раз
        logger.propagate = False

    return logger
