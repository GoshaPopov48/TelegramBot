import asyncio

from aiogram import types

from database import update_quiz_index, get_quiz_index, update_user_score, get_user_score
from quizData import quiz_data
from keyboard import generate_options_keyboard



# Функция определения пользователя и вопросов к нему
async def get_question(message, user_id):
    # Запрос из бд текущий индекс для вопроса
    current_question_index = await get_quiz_index(user_id)
    # Получение индекса правильного ответа
    correct_index = quiz_data[current_question_index]['correct_option']
    # Получаем список вариантов ответа
    opts = quiz_data[current_question_index]['options']
    # Генерация кнопок для текущего вопроса квиза
    # Аргументы - варианты ответа, значение правильного ответа(не индекс)
    kb = generate_options_keyboard(opts, opts[correct_index])
    # Отправка в чат сообщения с вопросами
    await message.answer(f"{quiz_data[current_question_index]['question']}", reply_markup=kb)

async def new_quiz(message):
    # Получаем id пользователя
    user_id = message.from_user.id
    # Сброс текущего значения индекса вопроса квиза
    current_question_index = 0
    new_score = 0
    await update_quiz_index(user_id, current_question_index)
    # Обновляем счетчик ответов
    await update_user_score(user_id, new_score)
    # Запрашиваем новый вопрос для квиза
    await get_question(message, user_id)

# Функция завершения квиза
async def completed_quiz(callback: types.CallbackQuery, current_question_index: int, corrent_score: int):
    current_question_index = await get_quiz_index(callback.from_user.id)
    corrent_score = await get_user_score(callback.from_user.id)

    if current_question_index < len(quiz_data):
        await get_question(callback.message, callback.from_user.id)
    else:
        await callback.message.answer(f"Это был последний вопрос. Квиз завершен!\nВаш результат: {corrent_score} Правильных ответов")

# Создаем функцию обновления прогресса квиза
async def progress_quiz(callback: types.CallbackQuery, is_correct: bool):
    current_quiz_index = await get_quiz_index(callback.from_user.id)
    current_score = await get_user_score(callback.from_user.id)

    current_quiz_index += 1
    if is_correct:
        current_score += 1
    
    await update_quiz_index(callback.from_user.id, current_quiz_index)
    await update_user_score(callback.from_user.id, current_score)
    return current_quiz_index, current_score

# Получаем правильный вариант ответа
async def get_correct_option(current_question_index: int):
    question = quiz_data[current_question_index]
    return question['options'][question['correct_option']]