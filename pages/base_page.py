from playwright.sync_api import Page


class BasePage:
    """
    Базовый класс для всех страниц приложения.
    Содержит методы для взаимодействия с веб-элементами.
    """

    def __init__(self, page: Page) -> None:
        """
        Инициализация базовой страницы.

        :param page: экземпляр Playwright Page.
        """
        self.page: Page = page
        self.timeout: int = 5000  # миллисекунды

    # ---------- Методы взаимодействия ----------

    def get_current_url(self) -> str:
        """
        Возвращает текущий URL страницы.

        :return: строка с текущим URL.
        """
        return self.page.url

    def wait_for_url(self, expected_url: str) -> None:
        """
        Ожидает, пока текущий URL станет равным ожидаемому.

        :param expected_url: ожидаемый URL.
        """
        self.page.wait_for_url(expected_url)

    def click(self, selector: str) -> None:
        """
        Выполняет клик по элементу с указанным селектором.

        :param selector: XPath или CSS-селектор элемента.
        """
        self.page.locator(selector).click()

    def send_keys_to_field(self, selector: str, text: str) -> None:
        """
        Очищает поле ввода и вводит указанный текст.

        :param selector: XPath или CSS-селектор поля ввода.
        :param text: текст для ввода.
        """
        self.page.locator(selector).fill(text)

    def is_element_visible(self, selector: str) -> bool:
        """
        Проверяет, виден ли элемент на странице.

        :param selector: XPath или CSS-селектор элемента.
        :return: True, если элемент видим, иначе False.
        """
        return self.page.locator(selector).is_visible()

    def get_element_text(self, selector: str) -> str | None:
        """
        Возвращает текстовое содержимое элемента, если он видим.

        :param selector: XPath или CSS-селектор элемента.
        :return: текст элемента или None, если элемент не виден.
        """
        if self.is_element_visible(selector):
            return self.page.locator(selector).text_content()
        return None

    def check_url(self, expected_url: str) -> bool:
        """
        Сравнивает текущий URL с ожидаемым.

        :param expected_url: ожидаемый URL.
        :return: True, если URL совпадают, иначе False.
        """
        return self.get_current_url() == expected_url

    def has_browser_errors(self) -> bool:
        """
        Проверяет наличие ошибок в консоли браузера.

        :return: True, если есть ошибки уровня 'error', иначе False.
        """
        errors = []
        self.page.on('console', lambda msg: errors.append(msg) if msg.type == 'error' else None)
        self.page.wait_for_timeout(self.timeout)
        return len(errors) > 0

    def get_browser_error_messages(self) -> list[str]:
        """
        Возвращает список сообщений об ошибках из консоли браузера.

        :return: список строк с текстами ошибок.
        """
        errors = []
        self.page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error' else None)
        self.page.wait_for_timeout(self.timeout)
        return errors
