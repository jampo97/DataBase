from src.get_api import GetApi


class GetEmployersVacancies(GetApi):
    """Вызов апи вакансий работодателя"""

    def __init__(self, company_id):
        super().__init__()
        self.company_id = company_id
        self.url = f"https://api.hh.ru/vacancies?employer_id={company_id}"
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
