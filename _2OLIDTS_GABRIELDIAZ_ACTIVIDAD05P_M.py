class Aviario:
    def __init__(self, aves_iniciales=None):
        # Usamos una lista vacía si no se proporcionan aves al inicio
        self.aves = aves_iniciales if aves_iniciales else []

    def mostrar(self, mensaje="Estado del aviario"):
        """Imprime la lista actual de forma elegante."""
        print(f"--- {mensaje} ---")
        if not self.aves:
            print("El aviario está vacío.")
        else:
            # Enumeramos para que sea más fácil de leer
            for i, ave in enumerate(self.aves, 1):
                print(f"{i}. {ave}")
        print("-" * 30)

    def agregar(self, *nuevas_aves):
        """Permite agregar una o varias aves a la vez usando *args."""
        for ave in nuevas_aves:
            self.aves.append(ave)
        print(f"✔ Se han agregado {len(nuevas_aves)} aves.")

    def eliminar_ultimas(self, cantidad=1):
        """Elimina N aves del final de forma segura."""
        eliminadas = 0
        for _ in range(cantidad):
            if self.aves:
                self.aves.pop()
                eliminadas += 1
            else:
                print("⚠ No hay más aves que eliminar.")
                break
        if eliminadas:
            print(f"✖ Se eliminaron {eliminadas} aves.")

def main():
    # 1. Instanciamos nuestro objeto
    mi_aviario = Aviario(["Loro gris", "Paloma de Diamante", "Loro verde"])
    
    # 2. Mostramos estado inicial
    mi_aviario.mostrar("Lista Original")

    # 3. Agregamos aves (podemos pasar cuantas queramos gracias al *args)
    mi_aviario.agregar("Guacamaya", "Periquito Australiano", "Cacatúa")
    mi_aviario.mostrar("Después de las inserciones")

    # 4. Eliminamos aves de forma masiva y segura
    mi_aviario.eliminar_ultimas(4)
    mi_aviario.mostrar("Estado Final")

if __name__ == "__main__":
    main()
