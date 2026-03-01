# QA Automation — Python + Selenium

Учебный проект по автоматизации тестирования на Python с использованием Selenium и pytest.
Тестируемый сайт: [https://www.saucedemo.com](https://www.saucedemo.com)

---

## Структура проекта

```
project/
├── pages/
│   ├── base_page.py        # Базовый класс с общими Selenium-методами
│   ├── login_page.py       # Page Object для страницы логина
│   └── inventory_page.py   # Page Object для страницы товаров
├── tests/
│   ├── test_login.py       # 3 теста: логин (валидный, неверный пароль, заблокирован)
│   └── test_inventory.py   # 2 теста: список товаров, добавление в корзину
├── conftest.py             # Фикстуры pytest (браузер, страницы, авторизация)
├── requirements.txt        # Зависимости проекта
└── README.md
```

---

## Установка

```bash
# Создать виртуальное окружение
python -m venv venv
source venv/bin/activate       # Linux/Mac
venv\Scripts\activate          # Windows

# Установить зависимости
pip install -r requirements.txt
```

---

## Запуск тестов

```bash
# Все тесты
pytest tests/ -v

# Только тесты логина
pytest tests/test_login.py -v

# С HTML-отчётом (нужен pytest-html)
pytest tests/ -v --html=report.html
```

---

## Описание тестов

### test_login.py
| Тест | Описание |
|------|----------|
| `test_valid_login` | Успешный вход → переход на /inventory |
| `test_invalid_password` | Неверный пароль → сообщение об ошибке |
| `test_locked_out_user` | Заблокированный пользователь → ошибка "locked out" |

### test_inventory.py
| Тест | Описание |
|------|----------|
| `test_products_are_displayed` | После входа список товаров не пустой |
| `test_add_product_to_cart` | Добавление товара → счётчик корзины = "1" |

---

## Паттерн Page Object Model (POM)

Каждая страница описана отдельным классом в `pages/`. Классы наследуются от `BasePage`,
который содержит общие методы работы с Selenium: `click`, `type_text`, `wait_for_element` и др.

---

## Технологии

- **Python 3.8+**
- **Selenium 4** — автоматизация браузера
- **pytest** — фреймворк для тестов
- **webdriver-manager** — автоматическая загрузка ChromeDriver
