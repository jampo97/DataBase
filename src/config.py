import os
from configparser import ConfigParser

my_filename = os.path.join(os.path.dirname(__file__), "..", "database.ini")


def config(filename=my_filename, section="postgresql"):
    """Сбор параметров для создания базы данных"""
    # create a parser
    parser = ConfigParser()
    # read config file
    parser.read(filename)
    db = {}
    if parser.has_section(section):
        params = parser.items(section)
        for param in params:
            db[param[0]] = param[1]
    else:
        raise Exception(f"Section {section} is not found in the {filename} file.")
    return db
