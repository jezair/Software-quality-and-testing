import pytest
from httpx import AsyncClient, ASGITransport
from main import app, User  # Імпортуємо 'app' та 'User' з main.py

# Дані, які завжди повертає ендпоінт /user
EXPECTED_USER_DATA = {
    "username": "john_doe",
    "age": 30,
    "email": "john@example.com"
}

# --- Таблиця Рішень (Правила R1-R4) ---
# (expected_status, expected_username, expected_age, should_pass_all_asserts, description)
#
# R1: Успіх - всі очікування збігаються з фактичними даними
# R2: Очікуємо інший username (повинно провалитися)
# R3: Очікуємо інший age (повинно провалитися)
# R4: Очікуємо інший статус (повинно провалитися, оскільки завжди 200)

test_data_decision_table = [
    (200, "john_doe", 30, True, "R1: Successful (all match)"),
    (200, "wrong_username", 30, False, "R2: Mismatched username"),
    (200, "john_doe", 99, False, "R3: Mismatched age"),
    (404, "john_doe", 30, False, "R4: Mismatched status code"),
    # Для ілюстрації R5 - перевірка, що відсутнє поле викликає помилку
    # (Це вимагає додаткової логіки, тому ми сконцентруємося на R1-R4 для простоти)
]


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "expected_status, expected_username, expected_age, should_pass_all_asserts, description",
    test_data_decision_table,
)
async def test_user_endpoint_via_decision_table(
        expected_status: int,
        expected_username: str,
        expected_age: int,
        should_pass_all_asserts: bool,
        description: str,
):
    """
    Автоматизований тест, реалізований за допомогою таблиці рішень.
    Кожен запуск тесту відповідає окремому правилу в таблиці.
    """
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/user")

    # Перевірка статусу відповіді
    status_match = (response.status_code == expected_status)

    # Якщо статус не 200, ми не можемо перевіряти тіло
    if response.status_code != 200:
        # У вашому випадку API завжди повертає 200, тому ця гілка перевіряє R4
        assert status_match == should_pass_all_asserts, f"[{description}] Статус відповіді не збігається з очікуванням."
        return

    # Якщо статус 200, перевіряємо тіло
    data = response.json()

    # Перевірка тіла відповіді
    username_match = (data.get("username") == expected_username)
    age_match = (data.get("age") == expected_age)

    # Загальний результат порівняння
    all_matches = status_match and username_match and age_match

    # Фінальна перевірка, яка визначає, чи повинен тест пройти
    # True, якщо all_matches == should_pass_all_asserts
    assert all_matches == should_pass_all_asserts, (
        f"[{description}] Неспівпадіння: "
        f"Статус ({response.status_code} vs {expected_status})={status_match}, "
        f"Username ({data.get('username')} vs {expected_username})={username_match}, "
        f"Age ({data.get('age')} vs {expected_age})={age_match}. "
        f"Очікуваний результат: {should_pass_all_asserts}"
    )