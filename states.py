from aiogram.fsm.state import StatesGroup, State

class BookingState(StatesGroup):
    choose_time = State()
    contact = State()
    cancel_reason = State()
