import asyncio
import logging
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "9072605373:AAHnpBOa7UC-W8gaVE7xKlUQoEsfSSYo7g8"
ADMIN_ID = 861070705

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def get_main_keyboard() -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[

            [InlineKeyboardButton(text="Занять денег", callback_data="borrow_money")],

            [InlineKeyboardButton(text="Признаться в любви", callback_data="confess_love")],

            [InlineKeyboardButton(text="Результат спорта", callback_data="sport_result")],
        ]
    )
    return keyboard


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Выбери действие:",
        reply_markup=get_main_keyboard(),
    )


@dp.callback_query(F.data == "borrow_money")
async def process_borrow_money(callback: types.CallbackQuery):
    user = callback.from_user
    await callback.message.answer("Запрос на заём денег отправлен! Ожидайте ответа.")
    await bot.send_message(
        ADMIN_ID,
        f"Пользователь {user.full_name} (@{user.username}, ID: {user.id}) нажал «Занять денег».",
    )
    await callback.answer()


@dp.callback_query(F.data == "confess_love")
async def process_confess_love(callback: types.CallbackQuery):
    user = callback.from_user
    await callback.message.answer("Ваше признание в любви успешно доставлено!")
    await bot.send_message(
        ADMIN_ID,
        f"Пользователь {user.full_name} (@{user.username}, ID: {user.id}) нажал «Признаться в любви».",
    )
    await callback.answer()


@dp.callback_query(F.data == "sport_result")
async def process_sport_result(callback: types.CallbackQuery):
    user = callback.from_user
    await callback.message.answer("Запрос на результат спорта принят! Проверяем данные...")
    await bot.send_message(
        ADMIN_ID,
        f"Пользователь {user.full_name} (@{user.username}, ID: {user.id}) нажал «Результат спорта».",
    )
    await callback.answer()


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
