from aiogram.fsm.state import State, StatesGroup

class BookingForm(StatesGroup):
    name = State()
    phone = State()
    service = State()
    date = State()
    time = State()
    confirm = State()
