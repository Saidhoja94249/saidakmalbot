import asyncio
from aiogram import Bot, Dispatcher, Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command,CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

inline_buttons=InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Register",callback_data="register")]

    ]
)

class RegisterState(StatesGroup):
    full_name=State()
    birth_date=State()
    phone_number=State()
    email=State()
    password=State()
    username=State()


    

from aiogram.filters import Command

TOKEN = "8469232656:AAGnWtVdzIfYEh7E1Q109Rdi1deFkUy_5GY"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(msg:Message):
    await msg.answer(f"Assalomu Alaykum {msg.from_user.full_name} ******* oyiniga xush kelibsiz",reply_markup=inline_buttons)

@dp.callback_query(F.data=="register")
async def register(call:CallbackQuery,state:FSMContext):
    await call.message.answer("Iltimos ismingiz va familiyangizni kiriting: ")
    await state.set_state(RegisterState.full_name)
    await call.answer()

@dp.message(RegisterState.birth_date)
async def register(msg:Message,state:FSMContext):
    await state.update_data(birth_date=msg.text)
    await msg.answer("tug'ilgan kuningizni kiriting")
    await state.set_state(RegisterState.phone_number)

@dp.message(RegisterState.phone_number)
async def register(msg:Message,state:FSMContext):
    await state.update_data(phone_number=msg.text)
    await msg.answer("telefon nomeringizni kiriting")
    await state.set_state(RegisterState.email)

@dp.message(RegisterState.email)
async def register(msg:Message,state:FSMContext):
    await state.update_data(email=msg.text)
    await msg.answer("emailingizni kiriting")
    await state.set_state(RegisterState.password)

@dp.message(RegisterState.password)
async def register(msg:Message,state:FSMContext):
    await state.update_data(password=msg.text)
    await msg.answer("parolingizni kiriting")
    await state.set_state(RegisterState.username)

@dp.message(RegisterState.username)
async def register(msg:Message,state:FSMContext):
    await state.update_data(username=msg.text)
    data=await state.get_data()
    await msg.answer(f"Sizning malumotlaringiz: \n Fullnameiz: {data["full_name"]} \n Tug'ilgan kuningiz: {data["birth_date"]} \n Telefon nomeringiz: {data["phone_number"] } \n Emailingiz: {data["email"]} \n Parolingiz: {data["password"]} \n Usernameingiz: {data["username"] }  ")
    await state.clear()

async def main():
    print("Bot is start...")
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())