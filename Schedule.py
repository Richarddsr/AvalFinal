
class Schedule():
    #constructor
    def __init__(self,codDoctor,type,data):
        self.__codDoctor = codDoctor
        self.__type = type
        self.__data = data
    #Getters
    @property
    def codDoctor(self):
        return self.__codDoctor
    
    @property
    def type(self):
        return self.__type
    
    @property
    def data(self):
        return self.__data
    
    #settres
    @codDoctor.setter
    def codDoctor(self,codDoctor):
        self.__codDoctor = codDoctor
    
    @data.setter
    def data(self,data):
        self.__data = data

    @type.setter
    def type(self,type):
        self.__type = type
    
    #Functions
    def __str__(self):
        return(
            f"data:{self.__data}\n"
            f"codDoctor:{self.__codDoctor}\n"
            f"type: {self.__type}"
        )

    def upadte_balance(self):
        print("Valor atualizado")
#Instancias
Schedule = Schedule("type", 44998, "codDoctor")

#Exit
print(Schedule.type)
print(Schedule.codDoctor)
print("=================")
print(Schedule.data)