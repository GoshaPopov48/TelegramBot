import aiosqlite

# Указываем имя нашей базы данных
DB_NAME ='quiz_bot.db'


async def create_table():
    # Соеденение с Базой данных (Если она не существует, то будет создана)
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('''CREATE TABLE IF NOT EXISTS quiz_state(user_id INTEGER PRIMARY KEY, question_index INTEGER)''')
        # Cоздаем таблицу которая будет хранить счет ответов пользователя
        await db.execute('''CREATE TABLE IF NOT EXISTS users(user_id INTEGER PRIMARY KEY, score INTEGER)''')
        # Сохраняем изменения
        await db.commit()

# Добавляем в базу нового пользователя и увеличиваем индекса на 1 после прохождения каждого вопроса
async def update_quiz_index(user_id, index):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('INSERT OR REPLACE INTO quiz_state (user_id, question_index) VALUES (?, ?)', (user_id, index))
        await db.commit()

# Функция получения текущего значения question_index в бд для пользователя
async def get_quiz_index(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        # Получения записи для заданного пользователя
        async with db.execute('SELECT question_index FROM quiz_state WHERE user_id = (?)', (user_id, )) as cursor:
            # Возвращаем результат
            results = await cursor.fetchone()
            if results is not None:
                return results[0]
            else:
                return 0
            
# Функция сохранения индексов ответа пользователя
async def get_user_score(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute('SELECT score FROM users WHERE user_id = ?', (user_id,)) as cursor:
         results = await cursor.fetchone()
         return results[0] if results else 0
        
# Функция обновления счетчика ответов
async def update_user_score(user_id, new_score):
    async with aiosqlite.connect(DB_NAME)as db:
        await db.execute("INSERT INTO users (user_id, score) VALUES (?, ?) ON CONFLICT(user_id) DO UPDATE SET score = excluded.score", (user_id, new_score))
        await db.commit()