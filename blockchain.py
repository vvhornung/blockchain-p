from datetime import datetime
from block import Block
from generator import generate_trans

class Blockchain:
    def __init__(self):
        self.chain = []
        self.dificultad = 0

    def add_block(self):
        start_time = datetime.now()
        prev_hash = self.chain[-1].hash if self.chain else None
        transaction = generate_trans()
        if transaction is None:
            print("No hay datos de transacción disponibles.")
            return
        new_block = Block(transaction, prev_hash, self.dificultad)
        self.chain.append(new_block)
        tiempo = (datetime.now() - start_time).total_seconds()
        print(f"Bloque minado en {tiempo:.2f} segundos.")
        if tiempo > 15:
            self.dificultad = max(0, self.dificultad - 1)
            print("La minería fue lenta. Dificultad disminuida.")
        else:
            self.dificultad += 1
            print("La minería fue rápida. Dificultad aumentada.")
        print(f"Dificultad actual: {self.dificultad} | Bloques totales: {len(self.chain)}")

    def remove_block(self, i):
        if not self.chain:
            print("No hay bloques para eliminar.")
            return
        if i < 0 or i > len(self.chain):
            print(f"Índice {i} fuera de rango.")
            return
        self.chain = self.chain[:i]
        print(f"Se eliminaron los bloques desde el índice {i}.")

    def verify_chain(self):
        if not self.chain:
            print("La cadena está vacía.")
            return False
        for i in range(1, len(self.chain)):
            bloque_actual = self.chain[i]
            bloque_anterior = self.chain[i - 1]
            if bloque_actual.prev_hash != bloque_anterior.hash:
                print(f"Bloque {i}: el hash del bloque anterior no coincide.")
                return False
            if bloque_actual.calculate_hash() != bloque_actual.hash:
                print(f"Bloque {i}: el hash almacenado es inválido.")
                return False
            if not bloque_actual.is_valid(bloque_actual.hash):
                print(f"Bloque {i}: el hash no cumple con la dificultad requerida.")
                return False
        print("La cadena de bloques es válida.")
        return True

    def change_block(self, i, new_info):
        if not self.chain:
            print("La cadena está vacía.")
            return
        if i < 0 or i >= len(self.chain):
            print(f"Índice {i} fuera de rango.")
            return
        self.chain[i].info = new_info
        print(f"El bloque {i} fue modificado con nueva información.")
