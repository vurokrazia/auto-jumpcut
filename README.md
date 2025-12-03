# 🎬 Auto Jumpcut

Sistema automático de recorte de silencios en videos. Detecta y elimina pausas sin contenido para crear versiones más dinámicas y fluidas.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-required-green.svg)](https://ffmpeg.org/)

> **Perfecto para:** Tutoriales, presentaciones, podcasts, screencasts y videos de iPhone

[🇬🇧 English Version](README_EN.md)

## 🚀 Instalación

### Requisitos Previos

1. **Python 3.8+** instalado
2. **FFmpeg** instalado y en PATH del sistema

#### Instalar FFmpeg:

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Linux (Fedora):**
```bash
sudo dnf install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

#### Verificar instalación:
```bash
python3 --version  # o python --version
ffmpeg -version
```

### Instalación Rápida

```bash
# Ejecutar script de instalación
chmod +x install.sh
./install.sh
```

### Instalación Manual

```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

## 📖 Uso Básico

### 1. Colocar video en carpeta input/

```bash
# Copiar tu video a la carpeta input/
cp tu_video.mov input/
```

### 2. Ejecutar el script principal

```bash
# Uso básico (usa configuración default)
python main.py input/tu_video.mov

# Con parámetros personalizados
python main.py input/tu_video.mov -t -45 -m 1000 -r 15
```

### Parámetros Disponibles

| Parámetro | Descripción | Default | Ejemplo |
|-----------|-------------|---------|---------|
| `video` | Ruta al video (requerido) | - | `input/video.mov` |
| `-t, --threshold` | Umbral de silencio (dBFS) | -40 | `-t -45` |
| `-m, --min-silence` | Duración mínima silencio (ms) | 500 | `-m 1000` |
| `-r, --retention` | % silencio a conservar | 10 | `-r 15` |
| `-o, --output` | Ruta de salida | auto | `-o output/video.mp4` |

### Ejemplos de Uso

```bash
# Recorte estándar
python main.py input/video.mov

# Detección más sensible (menos silencio cortado)
python main.py input/video.mov -t -50

# Detección más agresiva (más silencio cortado)
python main.py input/video.mov -t -35

# Solo cortar silencios largos (>1 segundo)
python main.py input/video.mov -m 1000

# Conservar 20% de cada silencio (más natural)
python main.py input/video.mov -r 20

# Combinación personalizada
python main.py input/video.mov -t -45 -m 800 -r 15 -o output/mi_video.mp4
```

## ⚙️ Configuración Avanzada

Edita [config.py](config.py) para cambiar valores por defecto:

```python
# Detección de silencios
SILENCE_THRESH = -40        # Umbral en dBFS
MIN_SILENCE_LEN = 500       # Mínimo en ms
SILENCE_RETENTION = 10      # % a conservar

# Calidad de salida
OUTPUT_FORMAT = 'same'      # 'same', 'mp4', 'mov', 'mkv'
OUTPUT_QUALITY = 'same'     # 'same', 'high', 'medium', 'low'
VIDEO_CODEC = None          # None, 'libx264', 'libx265'
AUDIO_CODEC = None          # None, 'aac', 'mp3'
```

## 📂 Estructura del Proyecto

```
demo/
├── main.py                  # Script principal
├── extract_audio.py         # Fase 1: Extracción de audio
├── detect_silence.py        # Fase 2: Detección de silencios
├── cut_video.py             # Fase 4: Corte de video
├── export_metadata.py       # Fase 5: Exportación de metadatos
├── config.py                # Configuración
├── requirements.txt         # Dependencias
├── PLAN_PROYECTO.md         # Plan técnico detallado
├── README.md                # Este archivo
│
├── input/                   # Videos de entrada
├── output/                  # Videos procesados
├── temp/                    # Archivos temporales
└── logs/                    # Metadatos y logs
```

## 🎯 Cómo Funciona

### Flujo del Proceso

1. **Extracción** → Separa audio del video y lee metadatos
2. **Análisis** → Detecta segmentos de silencio usando umbral de volumen
3. **Construcción** → Aplica % de retención y construye pila de segmentos
4. **Edición** → Recorta video manteniendo solo segmentos con contenido
5. **Exportación** → Genera video final + logs JSON/TXT

### Detección de Silencios

El sistema considera "silencio":
- **Silencio absoluto:** Amplitud ≈ 0
- **Ruido de fondo:** Nivel constante bajo sin variaciones

Parámetros clave:
- **Umbral (-40 dBFS):** Todo lo que esté por debajo se considera silencio
- **Duración mínima (500ms):** Pausas más cortas no se cortan
- **Retención (10%):** Conserva pequeña porción de cada silencio para naturalidad

## 📊 Salida del Proceso

Para cada video procesado se genera:

1. **Video limpio** → `output/video_clean.mov`
2. **Metadatos JSON** → `logs/video_clean_metadata.json`
3. **Log de texto** → `logs/video_clean_log.txt`

### Ejemplo de Metadatos JSON

```json
{
  "proceso": {
    "fecha_procesamiento": "2025-12-03T10:30:00",
    "version": "1.0.0"
  },
  "estadisticas": {
    "tiempo_total_original": "00:05:30.000",
    "tiempo_total_final": "00:03:45.500",
    "tiempo_eliminado": "00:01:44.500",
    "reduccion_porcentaje": 31.67
  },
  "segmentos_eliminados": [...]
}
```

## 🎨 Formatos Soportados

### Entrada
- Video: MP4, MOV (iPhone), MKV, AVI
- Audio: Cualquier formato que FFmpeg soporte

### Salida
- Configurable: MP4, MOV, MKV
- Por defecto: Mantiene formato original

## 🔧 Resolución de Problemas

### Error: "FFmpeg no encontrado"
```bash
# Verificar instalación
ffmpeg -version

# Si no está instalado, instalar y agregar a PATH
```

### Error: "ModuleNotFoundError: No module named 'pydub'"
```bash
# Instalar dependencias
pip install -r requirements.txt
```

### El video procesado se ve muy entrecortado
```bash
# Aumentar retención de silencio
python main.py input/video.mov -r 20

# O reducir sensibilidad
python main.py input/video.mov -t -50
```

### Se cortaron partes con voz
```bash
# Ajustar umbral más bajo (menos estricto)
python main.py input/video.mov -t -50

# O aumentar duración mínima de silencio
python main.py input/video.mov -m 1000
```

## 🧪 Probar con Video de Ejemplo

```bash
# 1. Colocar video de prueba
cp tu_video.mov input/test.mov

# 2. Probar diferentes configuraciones
python main.py input/test.mov -t -40 -r 10   # Estándar
python main.py input/test.mov -t -35 -r 5    # Agresivo
python main.py input/test.mov -t -50 -r 20   # Conservador

# 3. Comparar resultados en output/
```

## 📝 Calibración de Parámetros

### Recomendaciones por Tipo de Video

| Tipo de Video | Threshold | Min Silence | Retention |
|---------------|-----------|-------------|-----------|
| Presentación limpia | -40 dBFS | 500ms | 10% |
| Conversación casual | -45 dBFS | 800ms | 15% |
| Video con ruido de fondo | -35 dBFS | 500ms | 10% |
| Podcast/entrevista | -40 dBFS | 1000ms | 20% |
| Tutorial/clase | -42 dBFS | 600ms | 12% |

### Proceso de Calibración

1. Empezar con valores default
2. Revisar video procesado
3. Ajustar según resultado:
   - Muy entrecortado → Aumentar retention o threshold
   - Muy lento → Disminuir threshold o retention
   - Se cortó voz → Aumentar threshold (más negativo)

## 📄 Licencia

Este proyecto es de código abierto. Úsalo libremente para tus videos.

## 🤝 Contribuciones

¿Mejoras o sugerencias? ¡Son bienvenidas!

## 📚 Documentación Adicional

- [PLAN_PROYECTO.md](PLAN_PROYECTO.md) - Plan técnico detallado
- [config.py](config.py) - Configuración y parámetros

---

**¡Haz tus videos más dinámicos eliminando silencios automáticamente!** 🚀
