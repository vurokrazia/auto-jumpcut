# 🚀 Inicio Rápido

Guía de 5 minutos para empezar a usar **Auto Jumpcut** en Linux o macOS.

## ⚡ Instalación Express

### Paso 1: Verificar requisitos

Abre una terminal y ejecuta:

```bash
python3 --version
# Debe mostrar: Python 3.8 o superior

ffmpeg -version
# Debe mostrar información de FFmpeg
```

Si falta algo:

**Python:**
```bash
# Ubuntu/Debian
sudo apt install python3 python3-pip python3-venv

# macOS
brew install python3

# Fedora
sudo dnf install python3
```

**FFmpeg:**
```bash
# Ubuntu/Debian
sudo apt install ffmpeg

# macOS
brew install ffmpeg

# Fedora
sudo dnf install ffmpeg
```

### Paso 2: Instalar automáticamente

```bash
# Hacer ejecutable el script
chmod +x install.sh

# Ejecutar instalación
./install.sh
```

Este script:
- Crea entorno virtual Python
- Instala todas las dependencias
- Verifica que todo esté listo

## 🎬 Primer Uso

### 1. Copia tu video a la carpeta input/

```bash
cp ~/Videos/mi_video.mov input/
```

### 2. Activa el entorno virtual

```bash
source venv/bin/activate
```

### 3. Ejecuta el programa

```bash
python main.py input/mi_video.mov
```

### 4. ¡Listo!

Tu video procesado está en `output/mi_video_clean.mov`

## 🎯 Ejemplos Prácticos

### Video de iPhone (.mov)

```bash
# Básico
python main.py input/mi_video_iphone.mov

# Con ajustes para iPhone (suelen tener más ruido)
python main.py input/mi_video_iphone.mov -t -35 -r 12
```

### Presentación o Tutorial

```bash
# Configuración óptima para presentaciones
python main.py input/presentacion.mp4 -t -40 -m 800 -r 10
```

### Podcast o Entrevista

```bash
# Conservar más pausas naturales
python main.py input/podcast.mov -t -45 -m 1000 -r 20
```

### Conferencia con Ruido de Fondo

```bash
# Más agresivo con el corte
python main.py input/conferencia.mp4 -t -35 -m 500 -r 8
```

## 📊 Entender los Resultados

Después de procesar, encontrarás:

**En output/:**
```
output/
└── video_clean.mov          # Video procesado
```

**En logs/:**
```
logs/
├── video_clean_metadata.json  # Datos técnicos
└── video_clean_log.txt        # Reporte legible
```

### Ejemplo de Log:

```
⏱️  Duración original:     00:05:30
⏱️  Duración final:        00:03:45
🗑️  Tiempo eliminado:      00:01:45
📉 Reducción:             31.8%
```

## 🔧 Ajustes Rápidos

### Si el video quedó muy entrecortado:

```bash
# Aumentar retención de silencio
python main.py input/video.mov -r 20
```

### Si se cortaron partes con voz:

```bash
# Umbral más bajo (menos sensible)
python main.py input/video.mov -t -50
```

### Si quedan muchos silencios:

```bash
# Umbral más alto (más agresivo)
python main.py input/video.mov -t -35
```

## 📝 Parámetros Explicados

| Parámetro | ¿Qué hace? | Valor Default | Cuándo cambiar |
|-----------|------------|---------------|----------------|
| `-t` | Umbral de detección | -40 dBFS | Video con ruido: -35<br>Video limpio: -45 |
| `-m` | Duración mínima de silencio | 500 ms | Cortar solo pausas largas: 1000<br>Cortar todo: 300 |
| `-r` | % de silencio a conservar | 10% | Más natural: 20%<br>Más compacto: 5% |

## 🎓 Flujo de Trabajo Recomendado

1. **Primera prueba con defaults:**
   ```bash
   python main.py input/video.mov
   ```

2. **Revisar resultado** en `output/`

3. **Ajustar según necesites:**
   - Muy cortado → Aumentar `-r`
   - Muy lento → Disminuir `-r` o `-t`
   - Se cortó voz → Aumentar `-t` (más negativo)

4. **Repetir hasta satisfacción**

## 💡 Tips Profesionales

### Para videos de iPhone:
```bash
# Los iPhone suelen tener buen audio, usa settings estándar
python main.py input/iphone_video.mov -t -40 -r 12
```

### Para videos con múltiples personas hablando:
```bash
# Más conservador para no cortar cuando alguien hace pausa
python main.py input/debate.mov -t -45 -m 800 -r 18
```

### Para screencasts/tutoriales:
```bash
# Agresivo, pero conservar algo de naturalidad
python main.py input/tutorial.mp4 -t -38 -m 600 -r 10
```

### Para procesar múltiples videos:
```bash
# Bash script
for video in input/*.mov; do
    python main.py "$video"
done
```

## 🔄 Script de Procesamiento en Lote

Crea un archivo `batch_process.sh`:

```bash
#!/bin/bash

# Activar entorno virtual
source venv/bin/activate

# Procesar todos los videos en input/
for video in input/*.{mov,mp4,mkv}; do
    if [ -f "$video" ]; then
        echo "Procesando: $video"
        python main.py "$video" -t -40 -r 12
        echo "---"
    fi
done

echo "¡Todos los videos procesados!"
```

Usar:
```bash
chmod +x batch_process.sh
./batch_process.sh
```

## ❓ Problemas Comunes

### "FFmpeg no encontrado"
```bash
# Verificar instalación
which ffmpeg
ffmpeg -version

# Si no está instalado, ver arriba cómo instalarlo
```

### "No module named 'pydub'"
```bash
# Asegúrate de activar el entorno virtual primero
source venv/bin/activate

# Luego instalar dependencias
pip install -r requirements.txt
```

### "Permission denied: ./install.sh"
```bash
# Hacer el script ejecutable
chmod +x install.sh
```

### Video procesado no se reproduce
```bash
# Probar con formato específico
python main.py input/video.mov -o output/video.mp4
```

### Proceso muy lento
```bash
# Normal para videos largos
# Un video de 10 min puede tardar 2-5 minutos en procesarse
# Depende del CPU y la duración del video
```

## 🎨 Atajos Útiles

Agrega estas funciones a tu `~/.bashrc` o `~/.zshrc`:

```bash
# Alias rápido
alias videocut='source ~/path/to/demo/venv/bin/activate && python ~/path/to/demo/main.py'

# Función para procesar video rápido
quickcut() {
    cd ~/path/to/demo
    source venv/bin/activate
    python main.py "$1" -t -40 -r 12
    cd -
}
```

Uso:
```bash
# Con alias
videocut input/video.mov

# Con función
quickcut ~/Videos/video.mov
```

## 📚 Siguiente Paso

Una vez que domines lo básico, revisa:
- [README.md](README.md) - Documentación completa
- [config.py](config.py) - Configuración avanzada
- [PLAN_PROYECTO.md](PLAN_PROYECTO.md) - Detalles técnicos

## 🎉 ¡Listo!

Ya puedes procesar tus videos de iPhone y cualquier otro formato en Linux o macOS.

```bash
# Tu comando típico será algo como:
source venv/bin/activate
python main.py input/mi_video.mov -t -40 -r 12
```

**¡Disfruta creando videos más dinámicos!** 🚀
