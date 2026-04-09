from src.database import DBManager
from src.get_data_from_json import EmployerFromJson, VacanciesFromJson, VacancyFromJson
from src.get_employers import GetMyEmployers
from src.get_vacancies import GetEmployersVacancies

my_id_list = [51515, 45667, 974906, 2227671, 2353, 23427, 1808, 39305, 19370, 6041]


def user_input():
    """Функция ввода еще одного id и указание названия бд"""
    ui = input(f"Обработка данных о вакансиях работодателей. Их - {len(my_id_list)}. Введите еще один id работодателя")

    try:
        number = int(ui)
        if 1 < number <= 9999999:
            my_id_list.append(number)
            user_input()
        else:
            print("Ошибка: неверный id")
    except ValueError:
        print("Ошибка: это не id")

    db_name = input("Введите название базы данных")
    return db_name


if __name__ == "__main__":

    database_name = user_input()
    my_db = DBManager(database_name)
    my_db.create_database()
    my_db.create_tables()

    # обработка каждого работодателя по id
    for company_id in my_id_list:

        company_info_json = GetMyEmployers(company_id).answer()  # json файл с ответом по компании
        my_db.save_emp_data_to_table(company_info_json)  # сохранение работодателя в таблицу моей бд
        company_info = EmployerFromJson(company_info_json)  # класс для изменения json файла работодателя
        print(company_info.employer_url)  # сайт - карточка работодателя

        vacancies_info_json = GetEmployersVacancies(company_id).answer()  # json файл по списку всех вакансий компании
        vacancies_info = VacanciesFromJson(vacancies_info_json)  # класс для изменения json файла списка всех вакансий
        print(len(vacancies_info.items))  # количество вакансий у работодателя

        # обработка каждой вакансии работодателя
        for vacancy in vacancies_info.items:
            my_db.save_vac_data_to_table(vacancy)  # сохранение вакансии в таблицу моей бд

            vacancy_info = VacancyFromJson(vacancy)  # класс для изменения json файла вакансии
            print(vacancy_info.salary)

    my_db.get_companies_and_vacancies_count()  # получает список всех компаний и количество вакансий у каждой
    my_db.get_all_vacancies()  # получает список всех вакансий
    my_db.get_avg_salary()  # получает среднюю зарплату по вакансиям
    my_db.get_vacancies_with_higher_salary()  # получает список вакансий, с зарплатой выше средней
    my_db.get_vacancies_with_keyword()  # получает список всех вакансий, по ключевому слову в названии
