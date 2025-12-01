````markdown
# Configuración de Depuración USB y Duplicación de Pantalla en Windows

Este README guía paso a paso cómo configurar tu teléfono Android para usar **ADB** y **scrcpy**, tanto por **USB** como por **Wi-Fi**, evitando errores comunes en PowerShell.

---

## 1. Requisitos

1. **Windows 10/11**.
2. **Teléfono Android** con Android 5.0+.
3. **Depuración USB habilitada**.
4. Descargas necesarias:
   - [Android Platform-Tools (ADB)](https://developer.android.com/studio/releases/platform-tools) → descomprime en `C:\platform-tools`.
   - [scrcpy](https://github.com/Genymobile/scrcpy/releases) → descomprime en `C:\scrcpy-win64`.

---

## 2. Habilitar la Depuración USB en Android

1. En tu teléfono, ve a **Ajustes → Acerca del teléfono → Número de compilación**.
2. Toca 7 veces sobre **Número de compilación** hasta activar las **Opciones de desarrollador**.
3. Ve a **Ajustes → Sistema → Opciones de desarrollador → Depuración USB**.
4. Activa **Depuración USB**.

---

## 3. Verificar la Conexión USB en Windows

1. Conecta tu teléfono por USB.
2. Abre **PowerShell**.
3. Ejecuta:

```powershell
C:\platform-tools\adb.exe devices
````

* Aparecerá algo como:

```
List of devices attached
XXXXXXXXXXXX        unauthorized
```

4. **Mira la pantalla del teléfono** y acepta la depuración USB. Marca “**Siempre permitir desde esta computadora**”.
5. Vuelve a ejecutar `adb devices`:

```
XXXXXXXXXXXX        device
```

✅ Ahora la conexión USB está autorizada.

---

## 4. Configurar Conexión Wi-Fi (Opcional)

1. Con el teléfono conectado por USB, activa ADB TCP/IP:

```powershell
C:\platform-tools\adb.exe -s XXXXXXXXXXXX tcpip 5555
```

* Sustituye `XXXXXXXXXXXX` por el ID de tu dispositivo USB.

2. Desconecta el USB y conecta vía Wi-Fi:

```powershell
C:\platform-tools\adb.exe connect 192.168.X.X:5555
```

* Sustituye `192.168.X.X` por la IP de tu teléfono (ver en **Ajustes → Wi-Fi → Avanzado**).
* Acepta la autorización en el teléfono si aparece.

3. Verifica dispositivos conectados:

```powershell
C:\platform-tools\adb.exe devices
```

* Debe mostrar:

```
XXXXXXXXXXXX        device   (USB)
192.168.X.X:5555    device   (Wi-Fi)
```

---

## 5. Ejecutar scrcpy

* Por **USB**:

```powershell
C:\scrcpy-win64\scrcpy.exe -s XXXXXXXXXXXX
```

* Por **Wi-Fi**:

```powershell
C:\scrcpy-win64\scrcpy.exe -s 192.168.X.X:5555
```

> Si hay varios dispositivos, siempre indica `-s <serial>` para seleccionar uno.

---

## 6. Tips para Evitar Errores

1. **Error “unauthorized”** → revisa la autorización en el teléfono.
2. **Error “more than one device”** → indica explícitamente el dispositivo con `-s <serial>`.
3. Mantén **USB y Wi-Fi autorizados** si quieres tener ambos activos al mismo tiempo.
4. Reinicia ADB si hay problemas:

```powershell
C:\platform-tools\adb.exe kill-server
C:\platform-tools\adb.exe start-server
```

5. Asegúrate de que **la PC y el teléfono estén en la misma red Wi-Fi** para usar ADB por Wi-Fi.

---

## 7. Recursos

* [scrcpy FAQ](https://github.com/Genymobile/scrcpy/blob/master/FAQ.md)
* [ADB Guide](https://developer.android.com/studio/command-line/adb)

---

Con esto tendrás **USB y Wi-Fi funcionando sin errores**, y podrás usar scrcpy para duplicar la pantalla de tu Android en Windows fácilmente. ✅

```