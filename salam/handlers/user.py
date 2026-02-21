from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove

from states import BookingForm
from keyboards import (
    AVAILABLE_SERVICES, AVAILABLE_DATES, AVAILABLE_TIMES,
    make_keyboard, get_start_kb, get_confirm_kb, get_phone_kb
)

from db import add_booking

user_router = Router()

@user_router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Привет 👋 Добро пожаловать в барбершоп!\nНажмите 'Записаться 💈', чтобы выбрать удобное время.",
        reply_markup=get_start_kb()
    )

@user_router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "Я помогу вам записаться к нам в барбершоп.\n"
        "Просто нажмите 'Записаться 💈' или введите эту команду, и я пошагово спрошу ваше имя, номер телефона, нужную услугу, дату и время."
    )

@user_router.message(F.text == "Записаться 💈")
async def start_booking(message: Message, state: FSMContext):
    await state.set_state(BookingForm.name)
    await message.answer("Как вас зовут?", reply_markup=ReplyKeyboardRemove())

@user_router.message(BookingForm.name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(BookingForm.phone)
    await message.answer("Напишите ваш номер телефона или нажмите кнопку ниже:", reply_markup=get_phone_kb())

@user_router.message(BookingForm.phone)
async def process_phone(message: Message, state: FSMContext):
    phone = message.contact.phone_number if message.contact else message.text
    await state.update_data(phone=phone)
    await state.set_state(BookingForm.service)
    await message.answer("Выберите услугу:", reply_markup=make_keyboard(AVAILABLE_SERVICES))

@user_router.message(BookingForm.service)
async def process_service(message: Message, state: FSMContext):
    if message.text not in AVAILABLE_SERVICES:
        await message.answer("Пожалуйста, выберите услугу из списка ниже.")
        return
    await state.update_data(service=message.text)
    await state.set_state(BookingForm.date)
    await message.answer("Выберите дату:", reply_markup=make_keyboard(AVAILABLE_DATES))

@user_router.message(BookingForm.date)
async def process_date(message: Message, state: FSMContext):
    if message.text not in AVAILABLE_DATES:
        await message.answer("Пожалуйста, выберите доступную дату со клавиатуры.")
        return
    await state.update_data(date=message.text)
    await state.set_state(BookingForm.time)
    await message.answer("Выберите время:", reply_markup=make_keyboard(AVAILABLE_TIMES))

@user_router.message(BookingForm.time)
async def process_time(message: Message, state: FSMContext):
    if message.text not in AVAILABLE_TIMES:
        await message.answer("Пожалуйста, выберите доступное время.")
        return
    await state.update_data(time=message.text)
    
    data = await state.get_data()
    await state.set_state(BookingForm.confirm)
    
    text = (
        "Подтвердите запись:\n\n"
        f"Имя: {data['name']}\n"
        f"Телефон: {data['phone']}\n"
        f"Услуга: {data['service']}\n"
        f"Дата: {data['date']}\n"
        f"Время: {data['time']}"
    )
    await message.answer(text, reply_markup=get_confirm_kb())

from config import ADMIN_ID
from aiogram import Bot

@user_router.message(BookingForm.confirm)
async def process_confirm(message: Message, state: FSMContext, bot: Bot):
    if message.text == "Подтвердить":
        data = await state.get_data()
        add_booking(data['name'], data['phone'], data['service'], data['date'], data['time'])
        
        await message.answer("Вы успешно записаны! Ждём вас 💈", reply_markup=ReplyKeyboardRemove())
        
        # Уведомляем администратора
        admin_text = (
            "🔔 **Новая запись!**\n\n"
            f"👤 Имя: {data['name']}\n"
            f"📞 Телефон: {data['phone']}\n"
            f"✂️ Услуга: {data['service']}\n"
            f"🗓 Дата: {data['date']}\n"
            f"⏰ Время: {data['time']}"
        )
        try:
            await bot.send_message(chat_id=ADMIN_ID, text=admin_text, parse_mode="Markdown")
        except Exception as e:
            print(f"Не удалось отправить уведомление админу: {e}")
            
        await state.clear()
    elif message.text == "Отмена":
        await message.answer("Запись отменена.", reply_markup=ReplyKeyboardRemove())
        await state.clear()
    else:
        await message.answer("Пожалуйста, используйте кнопки 'Подтвердить' или 'Отмена'.")
