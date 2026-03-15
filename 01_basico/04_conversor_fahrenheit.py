def conversorFahrenheit(temperaturaCelsius):
    temperaturaFahrenheit= (temperaturaCelsius*9/5)+32
    return temperaturaFahrenheit

temperaturaCelsius = float(input("Digite a temperatura em celsius: "))

print(conversorFahrenheit(temperaturaCelsius))