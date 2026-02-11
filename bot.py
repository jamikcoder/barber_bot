import asyncio
from datetime import datetime, timedelta

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from config import BOT_TOKEN, ADMIN_ID
from keyboards import main_menu, back_menu, contact_kb, time_buttons
from states import BookingState
from database import add_booking, remove_booking, get_user_booking, get_all_bookings
from location.shop_location import LATITUDE, LONGITUDE

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

ALL_TIMES = ["14:30", "15:30", "16:30", "17:30", "19:00", "20:00", "21:00"]

# START
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "✂️ Assalomu alaykum!\nBarber online navbat botiga xush kelibsiz.",
        reply_markup=main_menu()
    )

# NARXLAR
@dp.message(F.text == "🖼 NARXLAR")
async def prices(message: Message):
    await message.answer_photo(
        photo=open("media/prices.jpg", "rb"),
        reply_markup=back_menu()
    )

# NAVBATLAR RO‘YXATI
@dp.message(F.text == "📋 NAVBATLAR RO‘YXATI")
async def list_times(message: Message):
    booked = get_all_bookings()
    text = "📋 BUGUNGI NAVBATLAR:\n\n"
    for t in ALL_TIMES:
        if t in booked:
            text += f"🔴 {t} — band\n"
        else:
            text += f"🟢 {t} — bo‘sh\n"
    await message.answer(text, reply_markup=back_menu())

# NAVBAT BAND QILISH
@dp.message(F.text == "⏰ NAVBAT BAND QILISH")
async def book_start(message: Message, state: FSMContext):
    booked = get_all_bookings()
    available = [t for t in ALL_TIMES if t not in booked]
    await message.answer(
        "⏰ Vaqtni tanlang:",
        reply_markup=time_buttons(available)
    )
    await state.set_state(BookingState.choose_time)

@dp.message(BookingState.choose_time)
async def choose_time(message: Message, state: FSMContext):
    if message.text == "🔙 ORQAGA":
        await state.clear()
        await message.answer("Asosiy menyu", reply_markup=main_menu())
        return

    await state.update_data(time=message.text)
    await message.answer(
        "📞 Raqamingizni qoldiring:",
        reply_markup=contact_kb()
    )
    await state.set_state(BookingState.contact)

@dp.message(BookingState.contact)
async def save_booking(message: Message, state: FSMContext):
    phone = message.contact.phone_number
    data = await state.get_data()

    add_booking(message.from_user.id, phone, data["time"])

    await message.answer(
        f"✅ Navbat band qilindi!\n🕒 {data['time']}\n\n❗ Iltimos kechikmang.",
        reply_markup=main_menu()
    )

    await bot.send_message(
        ADMIN_ID,
        f"🆕 Yangi navbat:\n"
        f"👤 {message.from_user.full_name}\n"
        f"📞 {phone}\n"
        f"🕒 {data['time']}"
    )

    await state.clear()

# MENING NAVBATIM
@dp.message(F.text == "👤 MENING NAVBATIM")
async def my_booking(message: Message):
    booking = get_user_booking(message.from_user.id)
    if not booking:
        await message.answer("❌ Sizda navbat yo‘q.", reply_markup=back_menu())
        return

    time_str = booking[0]
    now = datetime.now()
    h, m = map(int, time_str.split(":"))
    booking_time = now.replace(hour=h, minute=m, second=0)

    if booking_time < now:
        diff = "⏳ Vaqt o‘tib ketgan"
    else:
        delta = booking_time - now
        diff = f"⏳ {delta.seconds//3600} soat {(delta.seconds%3600)//60} daqiqa qoldi"

    await message.answer(
        f"🕒 Sizning navbatingiz: {time_str}\n{diff}",
        reply_markup=back_menu()
    )

# JOYLASHUV
@dp.message(F.text == "📍 JOYLASHUV")
async def location(message: Message):
    await message.answer_location(LATITUDE, LONGITUDE, reply_markup=back_menu())

# ORQAGA
@dp.message(F.text == "🔙 ORQAGA")
async def back(message: Message):
    await message.answer("Asosiy menyu", reply_markup=main_menu())

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
