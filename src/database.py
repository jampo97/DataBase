import psycopg2
from psycopg2 import sql

from src.config import config
from src.get_data_from_json import EmployerFromJson, VacancyFromJson


class DBManager:
    def __init__(self, database_name):
        self.dbname = database_name

    @staticmethod
    def connect_to_db(database_name):
        """Запуск базы данных"""
        params = config()  # вводим параметры из database.ini
        conn = psycopg2.connect(dbname=database_name, **params)  # Подключаемся к базе данных
        conn.autocommit = True  # коммит бд после каждого действия
        cur = conn.cursor()  # подключаем курсор
        return conn, cur

    def disconnect_to_bd(self, database_name):
        """Отключаем курсор, отключаемся от базы данных"""
        self.connect_to_db(database_name)[0].close()
        self.connect_to_db(database_name)[1].close()

    def create_database(self):
        """Создаем базу данных"""

        self.connect_to_db("postgres")
        cur = self.connect_to_db("postgres")[1]

        # Проверяем наличие базы данных, если есть - удаляем
        try:
            cur.execute(sql.SQL("DROP DATABASE {}").format(sql.Identifier(self.dbname)))
        except psycopg2.errors.InvalidCatalogName:
            print(f"База данных {self.dbname} не существует, пропускаем удаление.")

        # Создаем базу данных
        cur.execute(f"CREATE DATABASE {self.dbname}")

        self.disconnect_to_bd("postgres")

    def create_tables(self):
        """Создаем таблицы"""

        self.connect_to_db(self.dbname)
        cur = self.connect_to_db(self.dbname)[1]

        # Создаем таблицу employers
        cur.execute("""CREATE TABLE employers (
                            employer_id SERIAL PRIMARY KEY,
                            employer_name VARCHAR(255) NOT NULL,
                            num_open_vacancies INT,
                            description TEXT,
                            employer_url VARCHAR(255)
                                               )""")
        # Создаем таблицу vacancies
        cur.execute("""CREATE TABLE vacancies (
                            vacancy_id SERIAL PRIMARY KEY,
                            vacancy_name VARCHAR(255) NOT NULL,
                            vacancy_area VARCHAR(255) NOT NULL,
                            salary INT,
                            employer_id INT REFERENCES employers(employer_id),
                            vacancy_url VARCHAR(255)
                                               )""")
        self.disconnect_to_bd(self.dbname)

    def save_emp_data_to_table(self, data):
        self.connect_to_db(self.dbname)
        cur = self.connect_to_db(self.dbname)[1]

        my_emp = EmployerFromJson(data)
        cur.execute(
            "INSERT INTO employers(employer_id, employer_name, num_open_vacancies, description, employer_url) "
            "VALUES (%s, %s, %s, %s, %s)",
            (
                my_emp.employer_id,
                my_emp.employer_name,
                my_emp.num_open_vacancies,
                my_emp.description,
                my_emp.employer_url,
            ),
        )

        self.disconnect_to_bd(self.dbname)

    def save_vac_data_to_table(self, data):
        self.connect_to_db(self.dbname)
        cur = self.connect_to_db(self.dbname)[1]

        my_vac = VacancyFromJson(data)
        cur.execute(
            "INSERT INTO vacancies(vacancy_id, vacancy_name, vacancy_area, salary, employer_id, vacancy_url)"
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (
                my_vac.vacancy_id,
                my_vac.vacancy_name,
                my_vac.vacancy_area,
                my_vac.salary,
                my_vac.employer_id,
                my_vac.vacancy_url,
            ),
        )

        self.disconnect_to_bd(self.dbname)

    def get_companies_and_vacancies_count(self):
        """Получаем список уникальных работодателей и вакансий в таблице"""

        self.connect_to_db(self.dbname)
        cur = self.connect_to_db(self.dbname)[1]

        cur.execute("SELECT COUNT(DISTINCT employer_id), COUNT(DISTINCT vacancy_id) FROM vacancies")
        answer = cur.fetchone()
        print(answer)

        self.disconnect_to_bd(self.dbname)

    def get_all_vacancies(self):
        """Получаем список уникальных вакансий записанный в таблице"""

        self.connect_to_db(self.dbname)
        cur = self.connect_to_db(self.dbname)[1]

        cur.execute("""SELECT employer_name, vacancy_name, salary, vacancy_url  FROM vacancies
                       INNER JOIN employers USING (employer_id)
                    """)
        answer = cur.fetchall()
        print(answer)

        self.disconnect_to_bd(self.dbname)

    def get_avg_salary(self):
        """Получаем среднюю зарплату из таблицы"""

        self.connect_to_db(self.dbname)
        cur = self.connect_to_db(self.dbname)[1]

        cur.execute("SELECT AVG(salary) FROM vacancies")
        answer = cur.fetchone()
        # print(answer)

        self.disconnect_to_bd(self.dbname)
        return answer

    def get_vacancies_with_higher_salary(self):
        """Получаем список вакансий из таблицы с зарплатой выше средней"""

        self.connect_to_db(self.dbname)
        cur = self.connect_to_db(self.dbname)[1]
        cur.execute(f"SELECT * FROM vacancies WHERE salary > {self.get_avg_salary()[0]}")
        answer = cur.fetchall()
        print(answer)

        self.disconnect_to_bd(self.dbname)

    def get_vacancies_with_keyword(self):
        """Получаем список вакансий из таблицы по ключевому слову"""
        keyword = input("Введите ключевое слово")
        self.connect_to_db(self.dbname)
        cur = self.connect_to_db(self.dbname)[1]
        cur.execute(f"SELECT * FROM vacancies WHERE vacancy_name ILIKE '%{keyword}%' ")
        answer = cur.fetchall()
        print(answer)

        self.disconnect_to_bd(self.dbname)
