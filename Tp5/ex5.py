class Temperature:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (9 / 5) * celsius + 32

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit):
        return (5 / 9) * (fahrenheit - 32)

    @staticmethod
    def celsius_to_kelvin(celsius):
        return celsius + 273.15


c1 = 25
print(f"Celsius: {c1}")
print(f"Fahrenheit: {Temperature.celsius_to_fahrenheit(c1)}")
print(f"Kelvin: {Temperature.celsius_to_kelvin(c1)}\n")

f2 = 98.6
print(f"Fahrenheit: {f2}")
print(f"Celsius: {Temperature.fahrenheit_to_celsius(f2):.1f}")
print(f"Kelvin: {Temperature.celsius_to_kelvin(Temperature.fahrenheit_to_celsius(f2)):.2f}\n")

c3 = 0
print(f"Celsius: {c3}")
print(f"Fahrenheit: {Temperature.celsius_to_fahrenheit(c3)}")
print(f"Kelvin: {Temperature.celsius_to_kelvin(c3)}")

