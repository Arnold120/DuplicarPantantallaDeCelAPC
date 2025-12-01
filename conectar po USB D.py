import subprocess

def conectar_usb():
    adb_path = r"C:\platform-tools\adb.exe" # Ruta al adb.exe
    scrcpy_path = r"C:\scrcpy-win64-v3.3.3\scrcpy.exe" # Ruta al scrcpy.exe

    try:
        result = subprocess.run([adb_path, "devices"], capture_output=True, text=True, check=True)
        print("Dispositivos conectados:\n", result.stdout)

        lineas = result.stdout.strip().split("\n")
        dispositivos = [l.split()[0] for l in lineas[1:] if "device" in l]

        if dispositivos:
            serial = dispositivos[0]
            print(f"Teléfono conectado por USB: {serial}. Abriendo scrcpy...")
            subprocess.run([scrcpy_path, "-s", serial])
        else:
            print("No se detectó ningún dispositivo USB. Asegúrate de que la depuración USB esté activada.")

    except subprocess.CalledProcessError as e:
        print("Error al ejecutar adb o scrcpy:", e)

if __name__ == "__main__":
    conectar_usb()
