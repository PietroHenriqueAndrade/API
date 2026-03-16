from datetime import datetime

class Mensagem:
    
    def __init__(self, texto: str, autor: str):
        self.__texto = texto
        self.__autor = autor
        self.__data = datetime.now()

    def get_texto(self):
        return self.__texto

    def get_autor(self):
        return self.__autor

    def get_data(self):
        return self.__data

    def to_json(self):
        return {
            "texto": self.__texto,
            "autor": self.__autor,
            "data": self.__data.strftime("%Y-%m-%d %H:%M:%S")
        }