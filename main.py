import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters.command import Command

from handlers import router, cmd_start, cmd_quiz, right_answer, wrong_answer, cmd_help
from database import create_table

# Включение логирования 
logging.basicConfig(level=logging.INFO)

# тут указываем токен нашего бота для api 
API_TOKEN = '7323497423:AAHYxjkKdIoCobUUckgcYo9zplapNQurDvM'

 

# Объект Бота
bot = Bot(token=API_TOKEN)
# Диспатчер и включаем роутер
dp = Dispatcher()
dp.include_router(router)


# Запуск поллинга
async def main():
    await create_table()
    await dp.start_polling(bot)
    
    # Регистрация обработчиков
    dp.message.register(cmd_start, Command("start"))
    dp.message.register(cmd_quiz, F.text=="Начать игру")
    dp.message.register(cmd_quiz, Command("quiz"))
    dp.message.register(cmd_help, Command('help'))
    dp.callback_query.register(right_answer, F.data.startwith("right:"))
    dp.callback_query.register(wrong_answer, F.data.startwith("wrong:"))



if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Бот выключен')