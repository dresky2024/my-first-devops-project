import psycopg2
import time

# Даем базе 5 секунд, чтобы она успела полностью инициализироваться
print("Ждем запуска базы...")
time.sleep(5)

try:
    # ВАЖНО: host="db" — это имя сервиса из твоего docker-compose.yml!
    # Docker сам поймет, что "db" — это адрес контейнера с Postgres.
    conn = psycopg2.connect(
        dbname="postgres",
        user="postgres",
        password="mysecretpassword",
        host="db"
    )
    print("🚀 Успех! Приложение подключилось к базе данных.")
    
    cur = conn.cursor()
    cur.execute("SELECT version();")
    db_version = cur.fetchone()
    print(f"Инфо из базы: {db_version}")
    
    cur.close()
    conn.close()
except Exception as e:
    print(f"❌ Ошибка подключения: {e}")
