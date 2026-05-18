import math

def calcular_area_circulo(radio):
    """
    Calcula el área de un círculo dado su radio.
    Utiliza math.pi para obtener el valor de pi con alta precisión.
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    
    # La fórmula es: Área = π * r^2
    area = math.pi * (radio ** 2)
    return area

def iniciar_programa():
    print("--- Calculadora de Área de Círculos ---")
    print("Puedes usar cualquier unidad de medida (cm, m, in, etc.).")
    print("Escribe 'salir' en cualquier momento para terminar.\n")
    
    while True:
        entrada = input("Introduce el radio del círculo: ").strip().lower()
        
        if entrada == 'salir':
            print("¡Hasta luego!")
            break
            
        try:
            # Convertimos la entrada a número flotante
            radio = float(entrada)
            
            # Calculamos el área
            resultado = calcular_area_circulo(radio)
            
            # Mostramos el resultado redondeado a 2 decimales e indicando unidades genéricas
            print(f"-> Un círculo con radio de {radio:.2f} u tiene un área de: {resultado:.2f} u²\n")
            
        except ValueError as e:
            # Validamos si el error fue por número negativo o por texto no válido
            if "negativo" in str(e):
                print(f"Error: {e}\n")
            else:
                print("Error: Por favor, introduce un número válido o la palabra 'salir'.\n")

if __name__ == "__main__":
    iniciar_programa()