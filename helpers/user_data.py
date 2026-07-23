import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / '.env'
load_dotenv(ENV_PATH)


class PersonalData:
    """
    Корректные данные для авторизации, загружаемые из переменных окружения.
    """

    USER_EMAIL: str | None = os.getenv('USER_EMAIL')
    USER_PASSWORD: str | None = os.getenv('USER_PASSWORD')

    @classmethod
    def validate(cls) -> None:
        """
        Проверяет, что данные пользователя загружены. Если хотя бы одна переменная отсутствует,
        выбрасывает исключение с понятным сообщением.
        """
        if not cls.USER_EMAIL or not cls.USER_PASSWORD:
            raise EnvironmentError(
                "Переменные USER_EMAIL или USER_PASSWORD не найдены в .env!\n"
                "Убедитесь, что файл .env лежит в корне проекта."
            )


class IncorrectPersonalData:
    """Некорректные данные для авторизации (используются для негативных тестов)."""

    USER_EMAIL: str = "test"
    USER_PASSWORD: str = "test"


# Автоматическая проверка при импорте модуля
PersonalData.validate()
