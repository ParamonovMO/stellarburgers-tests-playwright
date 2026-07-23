import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage


class TestMainPage:
    """Класс с тестами для главной страницы сервиса."""

    @allure.title('Проверка корректного отображения главной страницы')
    def test_check_correct_page_display(self, main_page: MainPage) -> None:
        """
        Тест проверяет, что главная страница отображается корректно:
        - URL соответствует ожидаемому,
        - все основные элементы видны,
        - в логах браузера нет ошибок.

        :param main_page: фикстура с экземпляром главной страницы.
        """
        with allure.step('Проверить корректность отображения главной страницы'):
            assert main_page.check_correct_url(), 'URL не соответствует главной странице'
            assert main_page.check_all_elements(), 'Не все основные элементы видны'
            assert main_page.check_login_btn(), 'Кнопка "Войти в аккаунт" не отображается'

        with allure.step('Проверить отсутствие ошибок в логах браузера'):
            assert not main_page.has_browser_errors(), f"Ошибка при загрузке страницы: {main_page.get_browser_error_messages()}"

    @allure.title('Проверка перехода к странице логина')
    def test_click_login_btn_and_check_transition_login_page(self, main_page: MainPage, login_page: LoginPage) -> None:
        """
        Тест проверяет переход на страницу авторизации по клику на кнопку 'Войти в аккаунт':
        - URL становится страницей логина,
        - форма авторизации отображается,
        - в логах браузера нет ошибок.

        :param main_page: фикстура главной страницы.
        :param login_page: фикстура страницы авторизации.
        """
        with allure.step("Нажать на кнопку 'Войти в аккаунт'"):
            main_page.login_btn_click()

        with allure.step("Проверить, что открыта страница логина"):
            assert login_page.check_correct_url(), "URL не соответствует странице логина"
            assert login_page.check_auth_form_visible(), "Форма авторизации не отображается"

        with allure.step('Проверить отсутствие ошибок в логах браузера'):
            assert not login_page.has_browser_errors(), f"Ошибка при загрузке страницы: {login_page.get_browser_error_messages()}"
