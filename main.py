from funcionUno import validar_credenciales
from funcionDos import crear_paciente
from funcionTres import clasificar_costo

print("Bienvenido al sistema de gestión de pacientes")
print("***********************************************")

nombre=input("Ingrese su nombre de usuario: ")
contraseña=input("Ingrese su contraseña: ")
resultado=validar_credenciales(3,nombre,contraseña)

if (resultado==True):
    id=int(input("Ingrese el ID del paciente: "))
    nombres=input("Ingrese los nombres de la mascota: ")
    raza=input("Ingrese la raza de la mascota: ")
    edad=int(input("Ingrese la edad de la mascota: "))
    diagnostico=input("Ingrese el diagnóstico de la mascota: ")
    costo_servicio=int(input("Ingrese el costo del servicio: "))

    paciente=crear_paciente(id,nombres,raza,edad,diagnostico,costo_servicio)

    clasificacion=clasificar_costo(costo_servicio)
    print(f"Tu costo fue de {costo_servicio} y tu clasificación es: {clasificacion}")