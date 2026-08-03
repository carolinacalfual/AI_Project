# Sistema de recomendaciones simple

def recomendar():
    print("=== Sistema de Recomendación ===")

    edad = int(input("Ingrese su edad: "))
    genero = input("Ingrese su género favorito (acción, comedia, drama): ").lower()

    if edad < 13:
        if genero == "acción":
            print("Recomendación: Los Increíbles")
        elif genero == "comedia":
            print("Recomendación: Toy Story")
        else:
            print("Recomendación: Intensamente")

    elif edad < 18:
        if genero == "acción":
            print("Recomendación: Spider-Man")
        elif genero == "comedia":
            print("Recomendación: Jumanji")
        else:
            print("Recomendación: Enola Holmes")

    else:
        if genero == "acción":
            print("Recomendación: John Wick")
        elif genero == "comedia":
            print("Recomendación: ¿Qué pasó ayer?")
        else:
            print("Recomendación: La Teoría del Todo")

recomendar()