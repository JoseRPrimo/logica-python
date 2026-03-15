def conversor_fahrenheit(temperatura_celsius):
    temperatura_fahrenheit= (temperatura_celsius*9/5)+32
    return temperatura_fahrenheit

temperatura_celsius = float(input("Digite a temperatura em celsius: "))

print(conversor_fahrenheit(temperatura_celsius))