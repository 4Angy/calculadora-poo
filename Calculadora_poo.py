class Calculadora ():
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2

    def suma(self):
        resultado = self.num1 + self.num2
        print (f"El resultado de la suma es: {resultado}")
        
    def resta(self):
        resultado = self.num1 - self.num2
        print (f"El resultado de la resta es: {resultado}")
    
    def multi(self):
        resultado = self.num1 * self.num2
        print (f"El resultado de la multiplicacion es: {resultado}")
    
    def division(self):
        resultado = self.num1 // self.num2
        print (f"El resultado de la division es: {resultado}")

operacion = Calculadora(int(input("Ingresa el primer numero: ")),int(input("Ingresa el segundo numero: ")))
seleccion = int(input("que operacion quieres ver 1-suma 2-resta 3-multi 4-divi: "))

match seleccion:
    case 1:
        operacion.suma()
    case 2:
        operacion.resta()
    case 3:
        operacion.multi()
    case 4:
        operacion.division()
