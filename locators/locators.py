class MainPageLocators:
    """Локаторы главной страницы"""

    header_form = "//header[contains(@class, 'AppHeader_header__X9aJA')]"                         # Хедер
    personal_area_btn = "//p[text() = 'Личный Кабинет']"                                          # Кнопка личного кабинета
    constructor_btn = "//p[text() = 'Конструктор']"                                               # Кнопка конструктора
    order_feed_btn = "//p[text() = 'Лента Заказов']"                                              # Кнопка ленты заказов
    ingredients_form = "//div[contains(@class, 'BurgerIngredients')]"                             # Форма ингредиентов
    basket_form = "//div[contains(@class, 'BurgerConstructor_basket__container__2fUl3')]"         # Форма корзины
    constructor_top_bun = "//div[contains(@class, 'constructor-element_pos_top')]"                # Форма конструктора верхней булочки
    constructor_top_bottom = "//div[contains(@class, 'constructor-element_pos_bottom')]"          # Форма конструктора нижней булочки
    login_account_btn = "//button[contains(text(), 'Войти в аккаунт')]"                           # Кнопка войти в аккаунт
    title_main_page = "//h1[text() ='Соберите бургер']"                                           # Заголовок главной страницы


class LoginPageLocators:
    """Локаторы формы авторизации"""

    auth_form = "//div[contains(@class, 'Auth_login__3hAey')]"                                    # Форма авторизации
    email_input = "//input[contains(@name, 'name')]"                                              # Поле ввода email
    password_input = "//input[contains(@name, 'Пароль')]"                                         # Поле ввода пароля
    login_account_btn = "//button[text() = 'Войти']"                                              # Кнопка войти
    text_login_error = "//p[text() = 'Некорректный пароль']"                                      # Ошибка при вводе некорректных данных


class ProfilePageLocators:
    """Локаторы формы личного кабинета"""

    profile_form = "//div[contains(@class, 'Account_account__vgk_w')]"                            # Форма личного кабинета
    exit_btn = "//button[text() = 'Выход']"                                                       # Кнопка выход
