class Empleado:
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


    def set_id(self, id):
        self.__id=id
    def set_nombre(self,nombre):
        self.__nombre=nombre
    def set_departamento(self,departamento):
        self.__departamento=departamento
    def set_antiguedad(self,antiguedad):
        self.__antiguedad=antiguedad
    def set_salario(self,salario):
        self.__salario=salario

    #Metodo para aumentar salio por cierto porcentaje
    def aumentar_salario(self, porcentaje):
        self.__salario += self.__salario * (porcentaje / 100) 

    #Metodo para calcular bono por antiguedad
    def calcular_bono(self):
        return self.__salario * (self.__antiguedad * 0.05)
    
    def info(self):
        print(f"ID: {self.__id}, Nombre: {self.__nombre}, Departamento: {self.__departamento}, Antigüedad: {self.__antiguedad}, Salario: {self.__salario}")

#Se crea el empleado
emp = Empleado(100, "Juan", "Sistemas", 3, 1000)

#Prueba
print(emp.info())
emp.aumentar_salario(10)
print("Salario actualizado:", emp.get_salario())
print("Bono:", emp.calcular_bono())