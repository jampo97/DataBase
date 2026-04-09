class EmployerFromJson:
    """Сбор данных из json -  id компании"""

    def __init__(self, data):
        self.data = data
        self.employer_id = data["id"]
        self.employer_name = data["name"]
        self.num_open_vacancies = data["open_vacancies"]
        self.description = data["description"]
        self.employer_url = data["site_url"]


class VacanciesFromJson:
    """Сбор данных из json - все вакансии компании"""

    def __init__(self, data):
        self.data = data
        self.items = data["items"]
        self.num_open_vacancies = data["found"]


class VacancyFromJson:
    """Сбор данных из json - 1 вакансия компании"""

    def __init__(self, data):
        self.data = data
        self.vacancy_id = data["id"]
        self.vacancy_name = data["name"]
        self.vacancy_area = data["area"]["name"]
        self.vacancy_url = data["url"]
        self.employer_id = data["employer"]["id"]

        if data["salary"]:
            if data["salary"]["from"] and data["salary"]["to"]:
                self.salary = (data["salary"]["from"] + data["salary"]["to"]) / 2
            elif data["salary"]["from"] and not data["salary"]["to"]:
                self.salary = data["salary"]["from"]
            elif data["salary"]["to"] and not data["salary"]["from"]:
                self.salary = data["salary"]["to"]
        else:
            self.salary = 0
