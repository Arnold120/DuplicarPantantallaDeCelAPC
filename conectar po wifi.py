import subprocess

def conectar_wifi(ip):
    adb_path = r"C:\platform-tools\adb.exe"
    scrcpy_path = r"C:\scrcpy-win64-v3.3.3\scrcpy.exe"

    try:
        subprocess.run([adb_path, "connect", f"{ip}:5555"], check=True)
        print(f"Intentando conectar a {ip} vía Wi-Fi...")
        
        result = subprocess.run([adb_path, "devices"], capture_output=True, text=True, check=True)
        print("Dispositivos conectados:\n", result.stdout)
        
        if f"{ip}:5555" in result.stdout:
            print("Teléfono conectado vía Wi-Fi. Abriendo scrcpy...")
            subprocess.run([scrcpy_path, "-s", f"{ip}:5555"])
        else:
            print("No se pudo conectar vía Wi-Fi. Revisa la IP y que el teléfono esté en la misma red.")
    
    except subprocess.CalledProcessError as e:
        print("Error al ejecutar adb o scrcpy:", e)

if __name__ == "__main__":
    ip_del_celular = "XXX.XXX.XXX.XX"  # Reemplaza con la IP real del celular
    conectar_wifi(ip_del_celular)

