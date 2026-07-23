import allure
from pages.base_page import BasePage
from locators.locators import MainPageLocators
from data.urls import Urls


class MainPage(BasePage):
    """Класс для работы с главной страницей."""

    @allure.step('Проверка отображения хедера')
    def check_header_form(self) -> bool:
        """Проверяет видимость хедера."""
        return self.is_element_visible(MainPageLocators.header_form)

    @allure.step('Проверка отображения кнопки "Конструктор"')
    def check_constructor_btn(self) -> bool:
        """Проверяет видимость кнопки 'Конструктор'."""
        return self.is_element_visible(MainPageLocators.constructor_btn)

    @allure.step('Проверка отображения кнопки "Лента Заказов"')
    def check_orders_feed_form(self) -> bool:
        """Проверяет видимость кнопки 'Лента Заказов'."""
        return self.is_element_visible(MainPageLocators.order_feed_btn)

    @allure.step('Проверка отображения кнопки "Личный кабинет"')
    def check_personal_account_btn(self) -> bool:
        """Проверяет видимость кнопки 'Личный кабинет'."""
        return self.is_element_visible(MainPageLocators.personal_area_btn)

    @allure.step('Проверка отображения заголовка')
    def check_title_form(self) -> bool:
        """Проверяет видимость заголовка 'Соберите бургер'."""
        return self.is_element_visible(MainPageLocators.title_main_page)

    @allure.step('Проверка отображения формы ингредиентов')
    def check_ingredients_form(self) -> bool:
        """Проверяет видимость формы ингредиентов."""
        return self.is_element_visible(MainPageLocators.ingredients_form)

    @allure.step('Проверка отображения верхней булочки')
    def check_top_bun_form(self) -> bool:
        """Проверяет видимость верхней булочки в конструкторе."""
        return self.is_element_visible(MainPageLocators.constructor_top_bun)

    @allure.step('Проверка отображения нижней булочки')
    def check_bottom_bun_form(self) -> bool:
        """Проверяет видимость нижней булочки в конструкторе."""
        return self.is_element_visible(MainPageLocators.constructor_top_bottom)

    @allure.step('Проверка отображения корзины')
    def check_basket_form(self) -> bool:
        """Проверяет видимость корзины."""
        return self.is_element_visible(MainPageLocators.basket_form)

    @allure.step('Проверка отображения кнопки "Войти в аккаунт"')
    def check_login_btn(self) -> bool:
        """Проверяет видимость кнопки 'Войти в аккаунт'."""
        return self.is_element_visible(MainPageLocators.login_account_btn)

    @allure.step('Проверка текущего URL страницы')
    def check_correct_url(self) -> bool:
        """Проверяет, соответствует ли текущий URL главной странице."""
        return self.check_url(Urls.MAIN_URL)

    @allure.step('Проверка всех элементов главной страницы')
    def check_all_elements(self) -> bool:
        """
        Проверяет видимость всех ключевых элементов главной страницы.

        :return: True, если все элементы видны, иначе False.
        """
        return all([
            self.check_header_form(),
            self.check_constructor_btn(),
            self.check_orders_feed_form(),
            self.check_personal_account_btn(),
            self.check_title_form(),
            self.check_ingredients_form(),
            self.check_top_bun_form(),
            self.check_bottom_bun_form(),
            self.check_basket_form()
        ])

    @allure.step('Проверка корректного отображения главной страницы')
    def check_correct_main_page(self) -> bool:
        """
        Проверяет корректность отображения главной страницы (URL + все элементы).

        :return: True, если страница отображается корректно, иначе False.
        """
        return self.check_all_elements() and self.check_correct_url()

    @allure.step('Клик по кнопке "Войти в аккаунт"')
    def login_btn_click(self) -> None:
        """Выполняет клик по кнопке 'Войти в аккаунт'."""
        self.click(MainPageLocators.login_account_btn)

    @allure.step('Клик по кнопке "Личный кабинет"')
    def personal_area_btn_click(self) -> None:
        """Выполняет клик по кнопке 'Личный кабинет'."""
        self.click(MainPageLocators.personal_area_btn)
