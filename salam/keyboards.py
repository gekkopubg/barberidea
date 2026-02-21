from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

AVAILABLE_SERVICES = ["Стрижка", "Оформление бороды", "Комплекс"]
AVAILABLE_DATES = ["22.02", "23.02", "24.02", "25.02"]
AVAILABLE_TIMES = ["10:00", "12:00", "14:00", "16:00"]

def make_keyboard(items: list) -> ReplyKeyboardMarkup:
    buttons = [[KeyboardButton(text=item)] for item in items]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)

def get_start_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Записаться 💈")]],
        resize_keyboard=True
    )

def get_confirm_kb() -> ReplyKeyboardMarkup:
    return make_keyboard(["Подтвердить", "Отмена"])

def get_admin_kb() -> ReplyKeyboardMarkup:
    return make_keyboard(["Посмотреть все записи", "Удалить запись", "Добавить слоты", "Закрыть дату"])

def get_phone_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Отправить мой номер 📱", request_contact=True)]],
        resize_keyboard=True
    )
