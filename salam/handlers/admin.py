from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from config import ADMIN_ID
from keyboards import get_admin_kb

admin_router = Router()

@admin_router.message(Command("admin"))
async def cmd_admin(message: Message):
    if message.from_user.id != ADMIN_ID:
        return
    await message.answer("Добро пожаловать в админ-панель. Выберите действие:", reply_markup=get_admin_kb())

from db import get_all_bookings, delete_booking

@admin_router.message(F.text == "Посмотреть все записи")
async def view_bookings(message: Message):
    if message.from_user.id != ADMIN_ID:
        return
    bookings = get_all_bookings()
    if not bookings:
        await message.answer("Записей пока нет.")
        return
    
    text = "💈 Актуальные записи:\n\n"
    for b in bookings:
        text += f"ID: {b[0]} | {b[1]}\n📞 {b[2]}\nУслуга: {b[3]}\n🗓 {b[4]} в {b[5]}\nУДАЛИТЬ: /del_{b[0]}\n\n"
    await message.answer(text)

@admin_router.message(F.text.startswith("/del_"))
async def del_booking_cmd(message: Message):
    if message.from_user.id != ADMIN_ID:
        return
    try:
        booking_id = int(message.text.split("_")[1])
        delete_booking(booking_id)
        await message.answer(f"✅ Запись #{booking_id} удалена.")
    except Exception:
        await message.answer("Ошибка при удалении. Проверьте правильность команды.")

@admin_router.message(F.text.in_(["Добавить слоты", "Закрыть дату", "Удалить запись"]))
async def admin_actions(message: Message):
    if message.from_user.id != ADMIN_ID:
        return
    if message.text == "Удалить запись":
        await message.answer("Чтобы удалить запись, нажмите «Посмотреть все записи» и кликните на ссылку /del_ возле нужного клиента.")
    else:
        await message.answer(f"Действие '{message.text}' пока не реализовано (требуется сложная настройка календаря).")
