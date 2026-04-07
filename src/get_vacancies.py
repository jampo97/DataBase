from src.get_api import GetApi


class GetEmployersVacancies(GetApi):
    """Вызов вакансий работодателя"""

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
        """Получаем результат запроса"""
        return super().response()

    def answer(self):
        """Забираем нужные данные (коробка из 4 координат)"""
        answer = super().answer()
        return answer

    def total(self):
        """Получаем число открытых вакансий"""
        return self.answer()["found"]

    def vac_list(self):
        """Получаем список открытых вакансий"""
        return self.answer()["items"]

    # def __str__(self):
    #     """Список имен всех вакансий"""
    #     for vacancy in self.vac_list():
    #         print(vacancy["name"])

    def vac_dict(self):
        """Получаем список словарей открытых вакансий"""
        vacancy_list = []
        for vacancy in self.vac_list():
            vacancy_data={
                "vacancy_id":vacancy["id"],
                "name":vacancy["name"],
                "location":vacancy["area"]["name"],
                # "salary":vacancy["salary_range"]
            }
            vacancy_list.append(vacancy_data)
        return vacancy_list


if __name__ == "__main__":
    vac = GetEmployersVacancies(45667)
    vac_dict = vac.vac_dict()
    print(vac_dict)
