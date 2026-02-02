from servicios.servicio_log import ServicioLog

def main():
    print("=== PROGRAMA SEMANA 7: Constructores y Destructores ===")

    servicio = ServicioLog()

    servicio.registrar_evento("El programa inició correctamente.")
    servicio.registrar_evento("Se está ejecutando una acción del sistema.")
    servicio.registrar_evento("Se registró información importante.")

    print("Eventos registrados en registro.txt ✅")

    servicio.cerrar_log()
    print("Archivo cerrado manualmente ✅")

if __name__ == "__main__":
    main()
