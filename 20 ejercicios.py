def opcion1():
    vainilla = 0
    chocolate = 0
    fresa = 0

    for i in range(1, 6, 1):
        print("Sabores disponibles:\n1. Vainilla\n2. Chocolate\n3. Fresa")
        pedido = input(f"Cliente número {i}, ¿qué sabor desea llevar?: ").lower()

        if pedido == "1" or pedido == "vainilla":
            vainilla += 1
        
        elif pedido == "2" or pedido == "chocolate":
            chocolate += 1
        
        elif pedido == "3" or pedido == "fresa":
            fresa += 1
        
        else:
            print("Por favor, ingresar una opción válida")
        
    print(f"Pedido:\nVainilla: {vainilla}\nChocolate: {chocolate}\nFresa: {fresa}")

def opcion2():
    edad = int(input("Ingrese su edad: "))

    if edad < 13:
        print("No puede ingresar")
    
    elif 13 <= edad <= 17:
        print("Clase juvenil")
    
    elif 18 <= edad <= 59:
        print("Clase general")
    
    elif edad >= 60:
        print("Clase senior")

def opcion3():
    cafe = 4000
    te = 3500
    jugo = 5000

    pedido = input("¿Desea llevar café, té o jugo?: ").lower()
    cantidad = int(input(f"Cantidad de {pedido} que desea llevar: "))

    if pedido == "cafe":
        precio = cafe * cantidad
        print(f"Total a pagar: {precio}")
    
    elif pedido == "te":
        precio = te * cantidad
        print(f"Total a pagar: {precio}")

    elif pedido == "jugo":
        precio = jugo * cantidad
        print(f"Total a pagar: {precio}")


def opcion4():
    edad = int(input("Ingrese su edad: "))

    if edad < 12:
        print("Valor de la entrada: 8000")

    elif 12 <= edad <= 59:
        print("Valor de la entrada: 12000")
    
    elif edad >= 60:
        print("Valor de la entrada: 9000")

def opcion5():
    mascota = input("¿Qué tipo de mascota tiene?: ").lower()

    if mascota == "perro":
        print("Recomendación: croquetas para perro o comida balanceada.")

    elif mascota == "gato":
        print("Recomendación: croquetas para gato o alimento húmedo")

    elif mascota == "conejo":
        print("Recomendación: heno, verduras frescas y pellets para conejo")

def opcion6():
    hora = 5000
    hora_adicional = 3000

    carro = int(input("¿Cuántas horas estuvo su carro en el parqueadero?: "))

    if carro == 1:
        print(f"Total a pagar: {hora}")
    
    else:
        total = (carro - 1) * hora_adicional
        total = total + hora
        print(f"Total a pagar: {total}")

def opcion7():
    hora = int(input("Ingrese la hora de llegada de 0 a 23: "))

    if 6 <= hora <= 11:
        print("Mañana")

    elif 12 <= hora <= 17:
        print("Tarde")

    elif 18 <= hora <= 22:
        print("Noche")

    else:
        print("Fuera de horario") 

def opcion8():
    contador = 0

    for i in range(1, 7, 1):
        producto = int(input(f"Ingrese el precio del {i}° producto: "))

        if producto > 100000:
            contador += 1
    
    print(f"Cantidad de productos que cuestan más de 100000: {contador}")

def opcion9():
    servicio = input("¿Qué servicio desea?: ").lower()

    if servicio == "masaje" or servicio == "facial" or servicio == "manicure":
        print(f"El servicio {servicio} sí existe")
    
    else: 
        print("El servicio no existe")


def opcion10():
    cantidad = int(input("Ingrese la cantidad de clases asistidas en el mes: "))

    if cantidad < 5:
        print("Asistencia baja")

    elif 5 <= cantidad <= 8:
        print("Asistencia media")

    elif cantidad > 9:
        print("Asistencia alta")

def opcion11():
    opcion = 0
    contador = 0
    total_venta = 0
    cont_cono = 0
    cont_vaso = 0
    cont_banana = 0
    total_cono = 0
    total_vaso = 0
    total_banana = 0

    while opcion != 2:
        print("1. Registrar nuevo cliente\n2. Salir del menú")
        opcion = int(input("Ingrese una opción: "))
        cono = 3000
        vaso = 4000
        banana = 9000
        
        if opcion == 1:
            print("Cono: 3000\nVaso: 4000\nBanana split: 9000")
            producto = input("¿Qué producto desea?: ").lower()
            cantidad = int(input("Cantidad que desea: "))
            

            if producto == "cono":
                total = cono * cantidad
                print(f"Total de su venta: {total}")
                contador += 1
                total_venta += total
                total_cono = cont_cono + cantidad
            
            elif producto == "vaso":
                total = vaso * cantidad
                print(f"Total de su venta: {total}")
                contador += 1
                total_venta += total
                total_vaso = cont_vaso + cantidad
            
            elif producto == "banana split":
                total = banana * cantidad
                print(f"Total de su venta: {total}")
                contador += 1
                total_venta += total
                total_banana = cont_banana + cantidad
            
            else:
                print("Producto no existe")
        
        elif opcion == 2:
            print("Ha salido del menú")

        else:
            print("Opción no válida")

    if total_vaso < total_cono > total_banana:
    
        print(f"Total vendido: {total_venta}\nClientes atendidos: {contador}\nEl producto más vendido es Cono con un total de {total_cono} ventas")

    elif total_cono < total_vaso > total_banana:

        print(f"Total vendido: {total_venta}\nClientes atendidos: {contador}\nEl producto más vendido es Cono con un total de {total_vaso} ventas")

    elif total_vaso < total_banana > total_cono:

        print(f"Total vendido: {total_venta}\nClientes atendidos: {contador}\nEl producto más vendido es Cono con un total de {total_banana} ventas") 

def opcion12():
    bajo = 0
    medio = 0
    alto = 0

    for i in range(1, 6, 1):
        nombre = input(f"Ingrese nombre de la {i}° persona: ")
        dias = int(input(f"Dias asistidos de {nombre}: "))
        minuto = int(input("Minutos promedio entrenados al dia: "))

        if dias < 3:
            bajo += 1
        
        elif 3 <= dias <= 4:
            medio += 1
        
        else:
            alto += 1
    
    print(f"Bajo compromiso: {bajo}\nCompromiso medio: {medio}\nCompromiso alto: {alto}")


def opcion13():
    cafe = 4000
    capuchino = 7000
    pastel = 6000
    venta = 0
    descuento = 0
    opcion = ""
    total_dia = 0
    
    

    while opcion != 2:
        print("1. Nuevo cliente\n2. Salir")
        opcion = int(input("Ingrese una opción: "))
        

        if opcion == 1:
            print("Café: 4000\nCapuchino 7000\nPastel: 6000")
            pedido = ""
            subtotal = 0
            
            
            while pedido != "salir":

                pedido = input("¿Qué desea llevar?: ").lower()

                if pedido == "cafe":
                    cantidad = int(input(f"Cantidad de {pedido} que desea: "))
                    venta = cafe * cantidad
                    subtotal += venta
                
                elif pedido == "capuchino":
                    cantidad = int(input(f"Cantidad de {pedido} que desea: "))
                    venta = capuchino * cantidad
                    subtotal += venta
                
                elif pedido == "pastel":
                    cantidad = int(input(f"Cantidad de {pedido} que desea: "))
                    venta = pastel * cantidad
                    subtotal += venta
                
                elif pedido == "salir":
                    total_dia += subtotal
                    print("Gracias por su compra.")
                
                else:
                    print("Producto no disponible.")
                
            if subtotal > 20000:
                descuento = subtotal - (subtotal * 0.1)
                print(f"Subtotal: {subtotal}\nTotal a pagar con descuento: {descuento}")
                
            else:
                print(f"Total a pagar: {subtotal}")
        
        elif opcion == 2:
            print(f"Total acomulado del dia: {total_dia}")
                
def opcion14():
    total_persona = 0
    niño = 0
    adulto = 0
    adulto_mayor = 0
    sala = int(input("Capacidad total de la sala: "))
    n = int(input("Cantidad de personas que ingresaron a la sala: "))
    
    for i in range(1, n + 1, 1):
        edad = int(input(f"Ingrese edad de la {i}° persona: "))

        if edad < 18:
            niño += 1
            total_persona += 1
        
        elif 18 <= edad <= 59:
            adulto += 1
            total_persona += 1
        
        elif edad >= 60:
            adulto_mayor += 1
            total_persona += 1
    
    if sala == n:
        print(f"Total de personas ingresadas: {total_persona}\nNiños: {niño}\nAdultos: {adulto}\nAdultos mayores: {adulto_mayor}\nLa sala se llenó")

    else:
        print(f"Total de personas ingresadas: {total_persona}\nNiños: {niño}\nAdultos: {adulto}\nAdultos mayores: {adulto_mayor}\nLa sala no se llenó")
    

def opcion15():
    carro = 0
    moto = 0
    pago = 0
    valor_carro = 4000
    valor_moto = 2000  
    total = 0
    mayor = 0
    placa_mayor = ""


    for i in range(1, 9, 1):
        tipo = input("Tipo de vehículo: ").lower()
        placa = input("Placa del vehículo: ").lower()
        hora = int(input("Cantidad de horas parqueado: "))

        if tipo == "carro":
            carro += 1
            pago = valor_carro * hora
            total += pago

            if pago > mayor:
                mayor = pago
                placa_mayor = placa             
        
        elif tipo == "moto":
            moto += 1
            pago = valor_moto * hora
            total += pago

            if pago > mayor:
                mayor = pago
                placa_mayor = placa
                

    print(f"Total recaudado: {total}\nCarros que ingresaron: {carro}\nMotos que ingresaron: {moto}\nVehículo que más pago fue el de placa {placa_mayor}")
        
def opcion16():
    alimento = 0
    juguete = 0
    accesorio = 0
    compra_alimento = 0
    compra_juguete = 0
    compra_accesorio = 0


    for i in range(1, 11, 1):
        categoria = input("Ingrese categoría: ").lower()
        
        if categoria == "alimento":
            compra_alimento =  int(input("Ingrese valor de compra: "))
            compra_alimento += compra_alimento
            alimento += 1
        
        elif categoria == "juguete":
            compra_juguete =  int(input("Ingrese valor de compra: "))
            compra_juguete += compra_juguete
            juguete += 1
        
        elif categoria == "accesorio":
            compra_accesorio =  int(input("Ingrese valor de compra: "))
            compra_accesorio += compra_accesorio
            accesorio += 1

    if compra_juguete < compra_alimento > compra_accesorio:
            print(f"Alimento: {compra_alimento}\nJuguete: {compra_juguete}\nAccesorio: {compra_accesorio}\nLa categoría que más dinero generó fue Alimento")
    
    elif compra_alimento < compra_juguete > compra_accesorio:
            print(f"Alimento: {compra_alimento}\nJuguete: {compra_juguete}\nAccesorio: {compra_accesorio}\nLa categoría que más dinero generó fue Juguete")
    
    elif compra_alimento < compra_accesorio > compra_juguete:
            print(f"Alimento: {compra_alimento}\nJuguete: {compra_juguete}\nAccesorio: {compra_accesorio}\nLa categoría que más dinero generó fue Accesorio")

def opcion17():
    total = 0
    corte = 0
    cepillado = 0
    tintura = 0

    for i in range(1, 3, 1):
        nombre = input(f"Ingresar nombre del {i}° cliente: ")
        servicio = input(f"¿Qué servicio solicitó {nombre}?: ").lower()
        valor = int(input("Valor pagado: "))

        if servicio == "corte":
            corte += 1
            total += valor
        
        elif servicio == "cepillado":
            cepillado += 1
            total += valor
        
        elif servicio == "tintura":
            tintura += 1
            total += valor
        
    if cepillado < corte > tintura:
        print(f"Total del día: {total}\nClientes que solicitaron corte: {corte}\nClientes que solicitaron cepillado: {cepillado}\nClientes que solicitaron tintura: {tintura}\nCorte fue el servicio más solicitado")
    
    elif corte < cepillado > tintura:
        print(f"Total del día: {total}\nClientes que solicitaron corte: {corte}\nClientes que solicitaron cepillado: {cepillado}\nClientes que solicitaron tintura: {tintura}\nCepillado fue el servicio más solicitado")
    
    elif cepillado < tintura > corte:
        print(f"Total del día: {total}\nClientes que solicitaron corte: {corte}\nClientes que solicitaron cepillado: {cepillado}\nClientes que solicitaron tintura: {tintura}\nTintura fue el servicio más solicitado")

def opcion18():
    opcion = 0
    contador = 0
    promedio_general = 0
    suma_promedio = 0
    mejor = ""
    promedio_mejor = 0
    bajo = 0
    medio = 0
    alto = 0

    while opcion != 2:
        print("1. Registrar estudiante\n2. Salir")
        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:
            nombre = input("Ingrese nombre del estudiante: ")
            speak = float(input(f"Ingrese nota de speaking para {nombre}: "))
            listen = float(input(f"Ingrese nota de listening para {nombre}: "))
            read = float(input(f"Ingrese nota de reading para {nombre}: "))
            promedio = (speak + listen + read) / 3
            contador += 1
            suma_promedio += promedio

            if promedio < 60:
                bajo += 1
            
            elif 60 <= promedio <= 79:
                medio += 1

            else:
                alto += 1

            if promedio > promedio_mejor:
                promedio_mejor = promedio
                mejor = nombre
        
        elif opcion == 2:
            promedio_general = suma_promedio / contador
            print(f"Promedio general del grupo: {promedio_general}\nBajo: {bajo}\nMedio: {medio}\nAlto: {alto}\nEl mejor estudiante fue {mejor} con un promedio de {promedio_mejor}")
        
        else:
            print("Opción no válida")

def opcion19():
    agotado = 0
    bajo = 0
    normal = 0

    for i in range(1, 11, 1):

        nombre = input(f"Nombre del {i}° producto: ")
        cantidad = int(input(f"Cantidad de {nombre}: "))

        if cantidad == 0:
            agotado += 1
        
        elif 1 <= cantidad <= 5:
            bajo += 1
        
        elif cantidad >= 6:
            normal += 1 

    print(f"Agotados: {agotado}\nStock bajo: {bajo}\nStock normal: {normal}") 

def opcion20():
    total = 0
    basico = 0
    valor_basico = 50000 
    premium = 0
    valor_premium = 90000
    familiar = 0
    valor_familiar = 130000
    opcion = 0

    while opcion != 2:
        print("1. Registrar cliente\n2. Salir")
        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:
            nombre = input("Nombre: ")
            edad = int(input("Edad: "))
            plan = input("Ingrese plan deseado: ").lower()

            if plan == "basico":
                basico += 1
                total += valor_basico
            
            elif plan == "premium":
                premium += 1
                total += valor_premium
            
            elif plan == "familiar":
                familiar += 1
                total += valor_familiar
            
            else:
                print("El plan ingresado no exite.")
            
            if edad < 18:
                print("Registro juvenil")
            
            elif edad >= 60:
                print("Beneficio senior")
        
        elif opcion == 2:
            print("Ha salido del progama")

    if premium < basico > familiar:
        print(f"Total recaudado: {total}\nCantidad de clientes en básico: {basico}\nCantidad de clientes en premium: {premium}\nCantidad de clientes en familiar: {familiar}\nPlan más vendido: Básico")
            
    elif basico < premium > familiar:
        print(f"Total recaudado: {total}\nCantidad de clientes en básico: {basico}\nCantidad de clientes en premium: {premium}\nCantidad de clientes en familiar: {familiar}\nPlan más vendido: Premium")
            
    elif premium < familiar > basico:
        print(f"Total recaudado: {total}\nCantidad de clientes en básico: {basico}\nCantidad de clientes en premium: {premium}\nCantidad de clientes en familiar: {familiar}\nPlan más vendido: Familiar")

def opcion21():
    print("Ha salido del programa.")

selec = 0

while selec != 21:

    print()
    print("1. Heladería: sabor más pedido\n2. Gimnasio: acceso por edad\n3. Cafetería: total de una compra sencilla\n4. Cine: entrada según edad\n5. Tienda de mascotas: alimento por tipo de animal\n6. Parqueadero: cobro por horas\n7. Peluquería: turno del día\n8. Tienda deportiva: contar productos caros\n9. Spa: servicio disponible\n10. Academia de baile: asistencia")

    print("11. Heladería: factura de varios clientes\n12. Gimansio: promedio de rendimiento semanal\n13. Cafetería: descuento por consumo\n14. Cine: control de sala\n15. Parqueadero: control de vehículos\n16. Tienda de mascotas: ventas por categoría\n17. Peluquería: agenda de atención\n18. Centro de idiomas: evaluación de estudiantes\n19. Tienda de ropa deportiva: inventario crítico\n20. Club recreativo: control de membresías\n21. Salir del menú")
    

    selec = int(input("¿Qué ejercicio desea resolver?: "))
    print()

    if selec == 1:
        opcion1()

    elif selec == 2:
        opcion2()

    elif selec == 3:
        opcion3()

    elif selec == 4:
        opcion4()

    elif selec == 5:
        opcion5()

    elif selec == 6:
        opcion6()

    elif selec == 7:
        opcion7()

    elif selec == 8:
        opcion8()

    elif selec == 9:
        opcion9()

    elif selec == 10:
        opcion10()

    elif selec == 11:
        opcion11()

    elif selec == 12:
        opcion12()

    elif selec == 13:
        opcion13()

    elif selec == 14:
        opcion14()

    elif selec == 15:
        opcion15()

    elif selec == 16:
        opcion16()

    elif selec == 17:
        opcion17()

    elif selec == 18:
        opcion18()

    elif selec == 19:
        opcion19()

    elif selec == 20:
        opcion20()

    elif selec == 21:
        opcion21()
    
    else:
        print("Opción NO válida")
