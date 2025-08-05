import asyncio

from aiogram import types, F, Router
from aiogram.filters.command import Command
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from database import get_quiz_index, update_quiz_index, update_user_score, get_user_score
from quizController import new_quiz, get_question, completed_quiz, progress_quiz, get_correct_option
from quizData import quiz_data
from keyboard import remove_keyboard

router = Router()

# Создаем хендлеры кнопок

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    builder = ReplyKeyboardBuilder()
    builder.add(types.KeyboardButton(text="Начать игру"))
    await message.answer("Добро пожаловать в квиз!", reply_markup=builder.as_markup(resize_keyboard=True))

@router.message(F.text=="Начать игру")
@router.message(Command('quiz'))
async def cmd_quiz(message: types.Message):
    await message.answer("Давайте начнем квиз!")
    # Запускаем новый квиз
    await new_quiz(message)


@router.message(Command('help'))
async def cmd_help(message: types.Message):
    await message.answer("Команды бота:\n /start -  начать взаимодействие с ботом,\n /quiz - Начать квиз,\n /help - Помощь")


@router.callback_query(F.data.startswith("right:"))
async def right_answer(callback: types.CallbackQuery):
    # Извлекаем текст кнопки
    selected_option = callback.data.split(':')[1]
    # Удаляем клавиатуру
    await remove_keyboard(callback)
    # Выводим текст с правильным ответом
    await callback.message.answer(f"Ваш ответ: {selected_option}.\nВы правильно ответили!")
    # Обновляем прогресс
    current_question_index, current_score = await progress_quiz(callback, is_correct=True)
    # Следущий вопрос
    await completed_quiz(callback, current_question_index, current_score)

    

@router.callback_query(F.data.startswith("wrong:"))
async def wrong_answer(callback: types.CallbackQuery):
    # Извлекаем текст кнопки
    selected_option = callback.data.split(':')[1]
    # Удаляем клавиатуру
    await remove_keyboard(callback)
    # Получаем правильный ответ
    current_question_index = await get_quiz_index(callback.from_user.id)
    correct_option = await get_correct_option(current_question_index)

    # Выводим ответ
    await callback.message.answer(f"Ваш ответ: {selected_option} - Это неправильный ответ!\nПравильный ответ {correct_option}")
    # Обновляем прогресс 
    current_question_index, current_score = await progress_quiz(callback, is_correct=False)
    # Следущий вопрос
    await completed_quiz(callback, current_question_index, current_score)