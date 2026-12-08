class Curso:
    def __init__(self, titulo: str, nivel: str):
        self.titulo = titulo
        self.nivel = nivel.lower().strip()
        self._inscritos = []

    def inscribir(self, nombre_estudiante: str) -> bool:
        nombre_limpio = nombre_estudiante.strip()
        
        if not nombre_limpio:
            print(f"[Error] No se puede inscribir un nombre vacío en '{self.titulo}'.")
            return False
        
        if nombre_limpio in self._inscritos:
            print(f"[Aviso] '{nombre_limpio}' ya está inscrito en '{self.titulo}'.")
            return False
        
        self._inscritos.append(nombre_limpio)
        print(f"[OK] '{nombre_limpio}' inscrito correctamente en '{self.titulo}'.")
        return True

    def obtener_inscritos(self) -> list:
        # Se devuelve una copia para evitar modificaciones externas directas
        return self._inscritos.copy()

    def resumen(self) -> str:
        return (
            f"Curso: {self.titulo} | Nivel: {self.nivel.capitalize()} | "
            f"Inscritos: {len(self._inscritos)}"
        )