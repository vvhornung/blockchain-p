from blockchain import Blockchain

def menu():
    print("\n--- Simulador de Blockchain ---")
    print("1. Crear nueva cadena de bloques")
    print("2. Adicionar un bloque a la cadena")
    print("3. Verificar la integridad de la cadena")
    print("4. Eliminar bloques desde cierto índice")
    print("5. Alterar un bloque (modificar su información)")
    print("6. Ver todos los bloques")
    print("7. Salir")

def run_simulator():
    blockchain = None

    while True:
        menu()
        opcion = input("Seleccione una opción (1-7): ")

        if opcion == "1":
            blockchain = Blockchain()
            print("Nueva cadena de bloques creada.")

        elif opcion == "2":
            if blockchain:
                print("Iniciando minería y creación de nuevo bloque...")
                blockchain.add_block()
            else:
                print("Primero debe crear una cadena de bloques.")

        elif opcion == "3":
            if blockchain:
                print("Verificando la integridad de la cadena...")
                blockchain.verify_chain()
            else:
                print("No hay cadena de bloques para verificar.")

        elif opcion == "4":
            if blockchain:
                try:
                    index = int(input("Ingrese el índice a partir del cual eliminar bloques: "))
                    blockchain.remove_block(index)
                except ValueError:
                    print("Entrada inválida. Debe ser un número.")
            else:
                print("No hay cadena de bloques para modificar.")

        elif opcion == "5":
            if blockchain:
                try:
                    index = int(input("Ingrese el índice del bloque a modificar: "))
                    new_info = input("Ingrese la nueva información (en formato texto): ")
                    blockchain.change_block(index, new_info)
            
                except ValueError:
                    print("Entrada inválida.")
            else:
                print("No hay cadena de bloques para modificar.")

        elif opcion == "6":
            if blockchain and blockchain.chain:
                print("\nMostrando bloques actuales:")
                for i, block in enumerate(blockchain.chain):
                    print(f"\n--- Bloque {i} ---")
                    print(block)
            else:
                print("La cadena está vacía o no ha sido creada.")

        elif opcion == "7":
            print("Saliendo del simulador. ¡Hasta luego!")
            break

        else:
            print("Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    run_simulator()
