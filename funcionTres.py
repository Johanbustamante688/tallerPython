def clasificar_costo(costo_servicio):
    if costo_servicio <= 100000:
        print("Servicio de bajo costo")
    elif 100000 < costo_servicio <= 350000:
        print("Servicio de costo medio")
    elif costo_servicio >= 350000:
        print("Servicio de alto costo")
    else:
        print("Costo Invalido")