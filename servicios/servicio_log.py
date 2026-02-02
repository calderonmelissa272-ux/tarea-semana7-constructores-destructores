# servicios/servicio_log.py

from modelos.archivo_log import ArchivoLog


class ServicioLog:
    """
    Esta clase se encarga de la lógica del sistema.
    Usa el modelo ArchivoLog para registrar eventos.
    """

    def __init__(self):
        """
        CONSTRUCTOR del servicio.
        Aquí se crea un objeto ArchivoLog, por lo tanto se ejecuta su __init__ también.
        """
        self.log = ArchivoLog("registro.txt")

    def registrar_evento(self, evento):
        """Registra un evento en el archivo log."""
        self.log.escribir(f"[EVENTO] {evento}")

    def cerrar_log(self):
        """Cierra el archivo log de forma manual (buena práctica)."""
        self.log.cerrar()
