# Crear el diccionario con información académica ficticia
informacion_personal = {
    "nombre": "Dr. Camila Torres",
    "edad": 35,
    "ciudad": "Guayaquil",
    "profesion": "Docente universitaria"
}

# Modificar la ciudad de residencia
informacion_personal["ciudad"] = "Cuenca"

# Actualizar la profesión con un enfoque académico más específico
informacion_personal["profesion"] = "Investigadora en neurociencia cognitiva"

# Verificar si existe la clave "telefono", y agregarla si no está presente
if "telefono" not in informacion_personal:
    informacion_personal["telefono"] = "+593 987654321"

# Eliminar la clave "edad" por confidencialidad académica
informacion_personal.pop("edad", None)

# Imprimir el diccionario final
print("Información académica actualizada:")
print(informacion_personal)
