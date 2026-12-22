class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self.__celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero.")
        self.__celsius = value

    @property
    def kelvin(self):
        return self.__celsius + 273.15


temp1 = Temperature(25)

print("Celsius:", temp1.celsius)
print("Kelvin:", temp1.kelvin)

try:
    temp1.celsius = -300
except ValueError as error:
    print("Error:", error)
