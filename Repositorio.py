class Repositorio:
    def __init__(self,id,nombre,departamento,antiguedad,salario):
        self.__id=id
        self.__nombre=nombre
        self.__departamento=departamento
        self.__antiguedad=antiguedad
        self.__salario=salario

    def get_id(self):
        return self.__id
    def get_nombre(self):
        return self.__nombre
    def get_departamento(self):
        return self.__departamento
    def get_antiguedad(self):
        return self.__antiguedad
    def get_salario(self):
        return self.__salario
