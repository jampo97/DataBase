import requests


class GetApi:
    """Обработка апи запроса"""

    def __init__(self):
        self.url = None
        self.params = None
        self.headers = None

    def response(self):
        """Получаем результат запроса"""

        try:
            response = requests.get(url=self.url, params=self.params, headers=self.headers)
        except Exception:
            print(f"url - {self.url}, params - {self.params}, headers - {self.headers}")
            return False
        if response.status_code == 200:
            return response
        else:
            print("Запрос не был успешным.")
            return False

    def answer(self):
        """Забираем нужные данные в файл json"""
        data = self.response()
        answer = data.json()
        return answer
