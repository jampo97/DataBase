from src.get_employers import GetMyEmployers

employers_id = {"ТГК-1": 51515,
                "ТГК-2": 45667,
                "Транснефть - Балтика": 974906,
                "ФосАгро": 2227671,
                "Силовые Машины": 2353,
                "РЖД": 23427,
                "НОВАТЭК": 1808,
                "Газпром нефть": 39305,
                "Сегежа": 19370,
                "Северсталь": 6041}

if __name__ == "__main__":
    for company in employers_id:
        company_my_name = company  # ключ - название организации (мое)
        company_id = employers_id[company]  # значение - id организации

        company_info = GetMyEmployers(company_id)

        company_data = company_info.company_data()

        print(company_data)
