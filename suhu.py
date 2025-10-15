# Program Konversi Suhu
print("=== Program Konversi Suhu ===")

celcius = float(input("Masukkan suhu dalam Celcius: "))

# Rumus konversi
fahrenheit = (celcius * 9/5) + 32
kelvin = celcius + 273.15

# hasil
print(f"\nSuhu dalam Fahrenheit: {fahrenheit:.2f} °F")
print(f"Suhu dalam Kelvin    : {kelvin:.2f} K")