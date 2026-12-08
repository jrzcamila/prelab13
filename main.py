from tipos_curso import CursoGrabado, CursoEnVivo


def main():
    # 1. Creación de cursos
    curso_python = CursoGrabado("Introducción a Python", "principiante")
    curso_estructuras = CursoEnVivo(
        titulo="Estructuras de Datos",
        nivel="intermedio",
        horario="Martes y Jueves 18:00",
        plataforma="Zoom",
        cupo_max=2,
    )
    curso_git = CursoGrabado("Git y GitHub desde cero", "principiante")

    print("--- PRUEBAS DE INSCRIPCIÓN ---")
    # Inscripciones válidas
    curso_python.inscribir("Ana Gómez")
    curso_python.inscribir("Luis Pérez")

    # Intento de inscripción duplicada
    curso_python.inscribir("Ana Gómez")

    # Inscripciones en curso en vivo hasta llenar cupo (máx. 2)
    curso_estructuras.inscribir("Carlos Ruiz")
    curso_estructuras.inscribir("Marta Díaz")
    # Intento que excede el cupo
    curso_estructuras.inscribir("Jorge Soto")

    print("\n--- RESUMEN DE CURSOS (POLIMORFISMO) ---")
    catalogo = [curso_python, curso_estructuras, curso_git]

    for curso in catalogo:
        print(curso.resumen())

    print("\n--- FILTRADO POR NIVEL: PRINCIPIANTE ---")
    cursos_principiante = [c for c in catalogo if c.nivel == "principiante"]

    print(f"Total de cursos para principiantes encontrados: {len(cursos_principiante)}")
    for curso in cursos_principiante:
        print(f" - {curso.titulo}")


if __name__ == "__main__":
    main()