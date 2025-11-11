
# EJERCICIOS DE PYTHON - RIWI
# EJERCICIO 1
print(" PANADERÍA DE DON PANCHO ")
while True:
    cantidad = int(input("¿Cuántos panes desea comprar? "))
    
    if cantidad < 0:
        print(" Cantidad inválida")
    else:
        precio_unitario = 300
        total = cantidad * precio_unitario
        descuento = 0
        
        # Calcular descuento según cantidad
        if cantidad > 50:
            descuento = 0.20
            print("Descuento del 20%")
        elif cantidad > 20:
            descuento = 0.10
            print("Descuento del 10%")
        
        # Aplicar descuento
        total_con_descuento = total - (total * descuento)
        
        print(f"Total a pagar: ${total_con_descuento:,.0f}")
        break



# # EJERCICIO 2: 
 
# print(" CINE LA ESTRELLA ")
# while True:
#     edad = int(input("Ingrese su edad: "))
#     
#     if edad < 0:
#         print(" Edad inválida")
#     else:
#         if edad < 5:
#             precio = 0
#             print("¡Entrada gratis!")
#         elif edad <= 11:
#             precio = 5000
#         elif edad <= 59:
#             precio = 8000
#         else:  # 60 o más
#             precio = 4000
#             print("Descuento adulto mayor")
#         
#         print(f"Precio de la entrada: ${precio:,}")
#         break



# # EJERCICIO 3

# # ≥4 días = "¡Excelente disciplina!" + 1 punto
# # 2-3 días = "Bien, pero puedes dar más"
# # 0-1 día = "No aflojes, tú puedes mejorar"
# 
# print(" GIMNASIO SOLO LEVELING FIT ")
# dias = int(input("¿Cuántos días entrenaste esta semana? "))
# puntos = 0
# 
# if dias >= 4:
#     print("¡Excelente disciplina!")
#     puntos = 1
#     print(f"Ganaste {puntos} punto de energía")
# elif dias >= 2:
#     print("Bien, pero puedes dar más")
# else:
#     print("No aflojes, tú puedes mejorar")



# # EJERCICIO 4:
# # Sabores: chocolate=$4.000, vainilla=$3.500
# # Topping opcional = $1.000
# # Validar sabor no disponible
# 
# print(" HELADERÍA FROSTY ")
# sabor = input("Elige sabor (chocolate/vainilla): ").lower()
# 
# if sabor == "chocolate":
#     precio = 4000
# elif sabor == "vainilla":
#     precio = 3500
# else:
#     print(" Sabor no disponible")
#     precio = 0
# 
# if precio > 0:
#     topping = input("¿Desea topping? (si/no): ").lower()
#     if topping == "si":
#         precio += 1000
#     
#     print(f"Total a pagar: ${precio:,}")



# # EJERCICIO 5:
# # Libro = $25.000
# # Estudiante = 15% descuento
# # Cupón "LIBRO10" = 10% adicional (solo si es estudiante)
# 
# print("=== LIBRERÍA EL SABER ===")
# precio_libro = 25000
# 
# es_estudiante = input("¿Es estudiante? (si/no): ").lower()
# 
# if es_estudiante == "si":
#     # Aplicar descuento estudiante
#     precio_libro = precio_libro - (precio_libro * 0.15)
#     print(f"Descuento estudiante aplicado: ${precio_libro:,.0f}")
#     
#     cupon = input("¿Tiene cupón? Ingrese el código (o enter para saltar): ").upper()
#     if cupon == "LIBRO10":
#         precio_libro = precio_libro - (precio_libro * 0.10)
#         print("¡Cupón aplicado!")
#     elif cupon != "":
#         print("Cupón incorrecto, no aplica descuento")
# else:
#     print("Sin descuento de estudiante")
# 
# print(f"Total a pagar: ${precio_libro:,.0f}")



# # EJERCICIO 6:

# # 0-5 horas = $2.000 x hora
# # >5 horas = $2.000 x hora + multa $5.000
# # Validar horas negativas
# 
# print(" PARQUEADERO RAPIDCAR ")
# while True:
#     horas = int(input("¿Cuántas horas estuvo parqueado? "))
#     
#     if horas < 0:
#         print(" Horas inválidas")
#     else:
#         tarifa_hora = 2000
#         total = horas * tarifa_hora
#         
#         if horas > 5:
#             multa = 5000
#             total += multa
#             print(f"Multa por exceso de tiempo: ${multa:,}")
#         
#         print(f"Total a pagar: ${total:,}")
#         break



# # EJERCICIO 7:
# # Menú = $12.000
# # Bebida opcional = $3.000
# # IVA = 8% sobre total
#
# print(" RESTAURANTE EL SABOR COLOMBIANO ")
# precio_menu = 12000
# 
# bebida = input("¿Desea bebida? (si/no): ").lower()
# if bebida == "si":
#     precio_menu += 3000
# 
# # Aplicar IVA
# iva = precio_menu * 0.08
# total_con_iva = precio_menu + iva
# 
# print(f"Subtotal: ${precio_menu:,}")
# print(f"IVA (8%): ${iva:,.0f}")
# print(f"Total con IVA: ${total_con_iva:,.0f}")


# # EJERCICIO 8:
# 
# # Prueba técnica (70%) + Prueba lógica (30%)
# # Nota final: aprobado ≥3, revisión 2-3, reprobado <2
# # Validar notas entre 0.0 y 5.0
# 
# print(" EMPRESA TECNOPLUS - EVALUACIÓN ")
# 
# # Validar nota técnica
# while True:
#     nota_tecnica = float(input("Nota prueba técnica (0.0 - 5.0): "))
#     if 0.0 <= nota_tecnica <= 5.0:
#         break
#     print(" Nota inválida, debe estar entre 0.0 y 5.0")
# 
# # Validar nota lógica
# while True:
#     nota_logica = float(input("Nota prueba lógica (0.0 - 5.0): "))
#     if 0.0 <= nota_logica <= 5.0:
#         break
#     print(" Nota inválida, debe estar entre 0.0 y 5.0")
# 
# # Calcular nota final
# nota_final = (nota_tecnica * 0.7) + (nota_logica * 0.3)
# print(f"Nota final: {nota_final:.2f}")
# 
# # Evaluar resultado
# if nota_final >= 3:
#     print(" APROBADO")
# elif nota_final >= 2:
#     print(" REVISIÓN")
# else:
#     print(" REPROBADO")



# # EJERCICIO 9: 
# # Producto = $2.000
# # ≥30 unidades = 15% descuento, ≥10 = 5% descuento
# # Si total < $50.000 → envío $5.000
# 
# print("SUPERMERCADO AHORROMAX ")
# cantidad = int(input("¿Cuántos productos desea comprar? "))
# precio_unitario = 2000
# total = cantidad * precio_unitario
# descuento = 0
# 
# # Calcular descuento
# if cantidad >= 30:
#     descuento = 0.15
#     print("¡Descuento del 15%!")
# elif cantidad >= 10:
#     descuento = 0.05
#     print("¡Descuento del 5%!")
# 
# total_con_descuento = total - (total * descuento)
# 
# # Verificar costo de envío
# if total_con_descuento < 50000:
#     envio = 5000
#     print(f"Costo de envío: ${envio:,}")
# else:
#     envio = 0
#     print("¡Envío gratis!")
# 
# total_final = total_con_descuento + envio
# print(f"Total a pagar: ${total_final:,.0f}")



# # EJERCICIO 10: 
# # Edad ≥18 + documento = puede entrar
# # Edad <18 = entrada denegada
# # Edad ≥18 sin documento = debe presentar documento
# 
# print("=== CLUB NOCHE ESTELAR ===")
# edad = int(input("Ingrese su edad: "))
# 
# if edad < 18:
#     print(" ENTRADA DENEGADA - Debe ser mayor de 18 años")
# else:
#     tiene_documento = input("¿Tiene documento de identidad? (si/no): ").lower()
#     
#     if tiene_documento == "si":
#         print(" BIENVENIDO - Puede entrar")
#     else:
#         print(" DEBE PRESENTAR DOCUMENTO - No puede entrar sin identificación")

