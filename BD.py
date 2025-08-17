import psycopg2
from psycopg2 import extras
import dotenv
import os

dotenv.load_dotenv(override=True)

# Устанавливаем соединение с базой данных
with psycopg2.connect(
        host=os.getenv('DB_HOST'),
        database=os.getenv('DB_DATABASE'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD')
) as conn:
    # Создаем курсор
    with conn.cursor(cursor_factory=extras.DictCursor) as cursor:
        # Выполняем SQL-запрос
        query = "SELECT * FROM public.users WHERE name = %s"
        cursor.execute(query, (input('name: '),))
        # Получаем все результаты
        result = cursor.fetchone()

        cursor.execute("INSERT INTO users(name, id) values ('Alice', 22)")
        conn.commit()
conn.commit()
print(result)
8