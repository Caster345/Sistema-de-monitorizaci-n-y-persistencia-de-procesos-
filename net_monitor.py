import subprocess
import os
from datetime import datetime

def ejecutar_comando(comando):
    """Ejecuta un comando de sistema y retorna la salida limpia."""
    try:
        # Usamos shell=True y redirección de errores para estabilidad en Windows
        resultado = subprocess.check_output(
            comando, 
            shell=True, 
            stderr=subprocess.STDOUT, 
            stdin=subprocess.DEVNULL
        )
        return resultado.decode('latin-1', errors='replace')
    except Exception as e:
        return f"Error ejecutando [{comando}]: {str(e)}"

def generar_reporte_red(ruta_salida):
    """Genera una auditoría completa de la interfaz de red y conexiones."""
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Lista de comandos clave para la auditoría
    comandos = {
        "CONFIGURACIÓN IP": "ipconfig /all",
        "TABLA ARP (Dispositivos en Red)": "arp -a",
        "CONEXIONES ACTIVAS": "netstat -ano",
        "TABLA DE ENRUTAMIENTO": "route print",
        "PERFILES WIFI GUARDADOS": "netsh wlan show profiles",
        "DNS CACHE": "ipconfig /displaydns | findstr /R \"Record.Name\""
    }

    linea_div = "\n" + "="*60 + "\n"
    
    try:
        with open(ruta_salida, "w", encoding="utf-8") as f:
            f.write(f"AUDITORÍA DE RED - SISTEMA V1.3.2\n")
            f.write(f"Fecha/Hora: {ahora}\n")
            f.write(linea_div)

            for titulo, cmd in comandos.items():
                f.write(f"\n>>> {titulo} <<<\n")
                f.write(ejecutar_comando(cmd))
                f.write(linea_div)

        return True
    except Exception as e:
        # Si falla la escritura, intentamos loguear el error (si el sistema principal lo permite)
        print(f"[ERROR_NET] No se pudo escribir el reporte: {e}")
        return False

if __name__ == "__main__":
    # Prueba rápida de funcionamiento local
    test_path = "test_red.txt"
    if generar_reporte_red(test_path):
        print(f"Prueba completada. Reporte generado en: {test_path}")
