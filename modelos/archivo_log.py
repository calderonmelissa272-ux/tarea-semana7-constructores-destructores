# modelos/archivo_log.py

class ArchivoLog:
    """
    Esta clase representa un archivo de registro (log).
    Aquí se evidencia el uso de:

    - Constructor (__init__): abre el archivo y lo deja listo para escribir.
    - Destructor (__del__): intenta cerrar el archivo si aún está abierto.
    """

    def __init__(self, nombre_archivo="registro.txt"):
        """
        CONSTRUCTOR (__init__)
        Se ejecuta automáticamente cuando creamos el objeto.

        Inicializa el estado del objeto:
        - Guarda el nombre del archivo
        - Abre el archivo en modo "append" (agregar al final)
        """
        self.nombre_archivo = nombre_archivo
        self.archivo = open(self.nombre_archivo, "a", encoding="utf-8")
        self.archivo.write("== Se inició un nuevo registro ==\n")

    def escribir(self, mensaje):
        """Escribe un mensaje dentro del archivo."""
        self.archivo.write(mensaje + "\n")

    def cerrar(self):
        """
        Cierra el archivo manualmente.
        Esto es una buena práctica para asegurar el cierre del recurso.
        """
        if self.archivo and not self.archivo.closed:
            self.archivo.write("== Registro finalizado manualmente ==\n")
            self.archivo.close()

    def __del__(self):
        """
        DESTRUCTOR (__del__)
        Se ejecuta cuando el objeto es eliminado por el recolector de basura (garbage collector).

        Este método intenta liberar recursos:
        - Cierra el archivo si quedó abierto.
        
        IMPORTANTE:
        No siempre se ejecuta inmediatamente, depende del ciclo de vida del programa.
        """
        try:
            if self.archivo and not self.archivo.closed:
                self.archivo.write("== Registro finalizado desde el destructor (__del__) ==\n")
                self.archivo.close()
        except Exception:
            # Evita que el destructor genere errores al cerrar el programa
            pass
