def validar_credenciales(numero_intentos, nombre_usuario, contraseña_usuario):
    contador=0
    usuario_bd="LeoMessi"
    contraseña_bd= "Messi10"
    while(contador <= numero_intentos):
        if(nombre_usuario == usuario_bd and contraseña_usuario == contraseña_bd):
            print("Trabaje Papi👍")
            return True
        else:
            print("Te equivocaste, intenta de nuevo 🔒")
            contador += 1
            return False