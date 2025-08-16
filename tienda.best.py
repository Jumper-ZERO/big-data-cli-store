#!/usr/bin/env python3
import os
import json
from InquirerPy import inquirer, get_style
from InquirerPy.base import Choice

DATA_FILE = "productos.txt"
CART_FILE = "carrito.txt"

def cargar_carrito():
    if os.path.exists(CART_FILE):
        try:
            with open(CART_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    return []

def guardar_carrito(carrito):
    try:
        with open(CART_FILE, "w") as f:
            json.dump(carrito, f, indent=2)
    except Exception as e:
        print(f"Error al guardar carrito: {e}")

def limpiar_carrito():
    """Elimina el archivo del carrito"""
    try:
        if os.path.exists(CART_FILE):
            os.remove(CART_FILE)
    except Exception as e:
        print(f"Error al limpiar carrito: {e}")

def eliminar_del_carrito(carrito):
    """Permite eliminar productos del carrito"""
    if not carrito:
        print("El carrito está vacío.\n")
        return carrito
    
    choices = [
        Choice(name=f"{i+1}. {p['nombre']} (S/.{p['precio']})", value=i)
        for i, p in enumerate(carrito)
    ]
    choices.append(Choice(name="Cancelar", value=-1))
    
    seleccion = inquirer.select(
        message="Seleccione el producto a eliminar:",
        choices=choices,
        pointer=">",
        qmark="?",
        style=style,
        vi_mode=True,
    ).execute()
    
    if seleccion != -1:
        producto_eliminado = carrito.pop(seleccion)
        guardar_carrito(carrito)
        print(f"\n» {producto_eliminado['nombre']} eliminado del carrito.\n")
    
    return carrito

productos = [
    {"id": 1, "nombre": "Laptop", "precio": 2500},
    {"id": 2, "nombre": "Mouse", "precio": 50},
    {"id": 3, "nombre": "Teclado", "precio": 120},
    {"id": 4, "nombre": "Monitor", "precio": 900},
]

# Estilo: colores simples pero profesionales
style = get_style(
    {"questionmark": "#ff9d00", "answer": "#00ff00"},
    style_override=True
)

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def guardar_compra(carrito):
    try:
        with open(DATA_FILE, "a") as f:
            f.write(json.dumps(carrito) + "\n")
    except Exception as e:
        print(f"Error al guardar compra: {e}")

def ver_productos():
    print("PRODUCTOS DISPONIBLES")
    print("----------------------")
    for p in productos:
        print(f"{p['id']}. {p['nombre']} — S/.{p['precio']}")

def agregar_carrito(carrito):
    choices = [
        Choice(name=f"{p['id']} — {p['nombre']} (S/.{p['precio']})", value=str(p["id"]))
        for p in productos
    ]
    seleccion = inquirer.select(
        message="Seleccione un producto para agregar al carrito:",
        choices=choices,
        pointer=">",
        qmark="?",
        style=style,
        vi_mode=True,
    ).execute()
    
    producto = next((p for p in productos if str(p["id"]) == seleccion), None)
    
    if producto:
        carrito.append(producto)
        guardar_carrito(carrito)
        print(f"\n» {producto['nombre']} agregado al carrito.\n")
    
    return carrito

def ver_carrito(carrito):
    print("CARRITO ACTUAL")
    print("--------------")
    if not carrito:
        print(" (vacío)\n")
        return
    
    total = sum(p["precio"] for p in carrito)
    for i, p in enumerate(carrito, 1):
        print(f"{i}. {p['nombre']} — S/.{p['precio']}")
    print(f"\nTotal: S/.{total}\n")

def finalizar_compra(carrito):
    if not carrito:
        print("No hay productos en el carrito.\n")
        return []
    
    ver_carrito(carrito)
    confirm = inquirer.confirm(
        message="¿Confirmar compra?",
        default=True,
        qmark="?",
        style=style,
    ).execute()
    
    if confirm:
        guardar_compra(carrito)
        limpiar_carrito()  # Elimina el archivo del carrito
        print("\nCompra confirmada y guardada.\n")
        return []  # Retorna carrito vacío
    else:
        print("\nCompra cancelada.\n")
        return carrito  # Mantiene el carrito actual

def menu():
    carrito = cargar_carrito()  # Cargar carrito al inicio
    
    while True:
        clear_screen()
        print("==============================================")
        print("           SISTEMA DE VENTAS CLI              ")
        print("==============================================\n")
        
        opcion = inquirer.select(
            message="Menú principal:",
            choices=[
                "Ver productos",
                "Agregar al carrito",
                "Ver carrito",
                "Eliminar del carrito",
                "Finalizar compra",
                "Salir",
            ],
            pointer=">",
            qmark="?",
            style=style,
            vi_mode=True,
        ).execute()
        
        clear_screen()
        
        if opcion == "Ver productos":
            ver_productos()
        elif opcion == "Agregar al carrito":
            carrito = agregar_carrito(carrito)
        elif opcion == "Ver carrito":
            ver_carrito(carrito)
        elif opcion == "Eliminar del carrito":
            carrito = eliminar_del_carrito(carrito)
        elif opcion == "Finalizar compra":
            carrito = finalizar_compra(carrito)
        elif opcion == "Salir":
            limpiar_carrito()  # Limpia el carrito al salir
            print("Saliendo...")
            break
        
        input("Presione ENTER para continuar...")

if __name__ == "__main__":
    menu()
