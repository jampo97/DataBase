from src.get_api import GetApi
from src.get_vacancies import GetEmployersVacancies


class GetMyEmployers(GetApi):
    """Вызов работодателей"""

    def __init__(self, company_id):
        super().__init__()
        self.company_id = company_id
        self.url = f"https://api.hh.ru/employers/{company_id}"
        self.params = {
            # "area":
        }
        self.headers = {
            "User-Agent": "api-test-agent",
        }

    def response(self):
        """Получаем результат запроса апи"""
        return super().response()

    def answer(self):
        """Получаем полный ответ в формате json"""
        answer = super().answer()
        return answer

    def company_name(self):
        """Возвращаем название компании"""
        return self.answer()["name"]

    def num_open_vacancies(self):
        """Возвращаем количество открытых вакансий"""
        return self.answer()["open_vacancies"]

    def company_data(self):
        """Возвращаем список открытых вакансий"""

        all_vac = GetEmployersVacancies(self.company_id)

        return {"company_name": self.company_name(),
                "num_open_vacancies": self.num_open_vacancies(),
                "vac_dict":all_vac.vac_dict()
                }
