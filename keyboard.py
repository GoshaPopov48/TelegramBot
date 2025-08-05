import asyncio
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder
from aiogram import types



def generate_options_keyboard(answer_options, right_answer):
    # Сборщик клавиатуры
    builder = InlineKeyboardBuilder()

    # Цикл - создаем 4 inline кнопки(callback-кнопки)
    for option in answer_options:
        builder.add(types.InlineKeyboardButton(
            # Текст на кнопках (варианты ответов из quiz_data)
            text=option,
            # Присваиваем данные для колбэк запроса.
            # Если ответ верный сформируется колбэк-запрос с данными 'right_answer'
            # Если ответ неверный сформируется колбэк-запрос с данными 'wrong_answer'
            callback_data=f"right:{option}" if option == right_answer else f"wrong:{option}"
        ))
    
    # Выводим по одной кнопке в столбик
    builder.adjust(1)
    return builder.as_markup()

# Функция удаления клавиатуры
async def remove_keyboard(callback: types.CallbackQuery):
    await callback.bot.edit_message_reply_markup(
        chat_id=callback.from_user.id,
        message_id=callback.message.message_id,
        reply_markup=None
    )