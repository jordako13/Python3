asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
for asignatura in asignaturas[:]:
    nota = float(input(f"¿Qué nota has sacado en {asignatura}? "))
    if nota >= 5:
        asignaturas.remove(asignatura)
print("Tienes que repetir las siguientes asignaturas:")
for asignatura in asignaturas:
    print("-", asignatura)