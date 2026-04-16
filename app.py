import sqlite3

# Conexión a la base de datos
conn = sqlite3.connect("PARTICIPACION.db")

# Eliminar la tabla cursos si ya existe
conn.execute("DROP TABLE IF EXISTS cursos")

# Crear la tabla cursos
conn.execute(
    """
    CREATE TABLE cursos (
        id INTEGER PRIMARY KEY,
        descripcion TEXT NOT NULL,
        horas INTEGER NOT NULL
    )
    """
)

# Insertar registros de prueba en cursos
conn.execute("INSERT INTO cursos (descripcion, horas) VALUES ('Java principiante', 20)")
conn.execute("INSERT INTO cursos (descripcion, horas) VALUES ('Python de 0 a experto', 40)")

# Eliminar la tabla estudiantes si ya existe
conn.execute("DROP TABLE IF EXISTS estudiantes")

# Crear la tabla estudiantes
conn.execute(
    """
    CREATE TABLE estudiantes (
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        fecha_nacimiento DATE NOT NULL
    )
    """
)

# Insertar un registro de prueba en estudiantes
conn.execute("INSERT INTO estudiantes (nombre, apellidos, fecha_nacimiento) VALUES ('Bruno', 'Diaz', '1980-12-20')")

# Eliminar la tabla inscripciones si ya existe
conn.execute("DROP TABLE IF EXISTS inscripciones")

# Crear la tabla inscripciones
conn.execute(
    """
    CREATE TABLE inscripciones(
        id INTEGER PRIMARY KEY,
        fecha TEXT NOT NULL,
        curso_id INTEGER NOT NULL,
        estudiante_id INTEGER NOT NULL,
        FOREIGN KEY (curso_id) REFERENCES cursos(id),
        FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
    )
    """
)

# Insertar un registro de prueba en inscripciones
conn.execute(
    "INSERT INTO inscripciones (fecha, estudiante_id, curso_id) VALUES ('2024-10-31', 1, 2)"
)

# Guardar los cambios
conn.commit()

# Mostrar los cursos
print("\nCURSOS")
cursor_cursos = conn.execute("SELECT * FROM cursos")
for row in cursor_cursos:
    print(row)

# Mostrar los estudiantes
print("\nESTUDIANTES")
cursor_estudiantes = conn.execute("SELECT * FROM estudiantes")
for fila in cursor_estudiantes:
    print(fila)

# Mostrar las inscripciones
print("\nINSCRIPCIONES")
cursor_inscripciones = conn.execute("SELECT * FROM inscripciones")
for fila in cursor_inscripciones:
    print(fila)

# Cerrar la conexión al final
conn.close()
