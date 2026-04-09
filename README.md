# Проект № 3. Поиск вакансий с подключением БД

## Модуль main.py

Содержит вводные данные и функцию взаимодействия с пользователем, сохранение данных в БД

## Модули get_api.py, get_employers.py, get_vacancies.py

Получение ответа на апи запрос м обработка ошибок

## Модуль get_data_from_json.py

Создает возможности редактирования добавления и удаления файлов на уровне json/
Классы EmployerFromJson, VacanciesFromJson, VacancyFromJson

## Модуль database.py

### Класс DBManager

create_database # создает базу данных
create_tables # создает указанные таблицы
save_emp_data_to_table и save_vac_data_to_table # сохраняет данные в таблицы
get_companies_and_vacancies_count()  # получает список всех компаний и количество вакансий у каждой
get_all_vacancies()  # получает список всех вакансий
get_avg_salary()  # получает среднюю зарплату по вакансиям
get_vacancies_with_higher_salary()  # получает список вакансий, с зарплатой выше средней
get_vacancies_with_keyword()  # получает список всех вакансий, по ключевому слову в названии

## Вспомогательный модуль config.py

Содержит параметры для подключения к базе данных