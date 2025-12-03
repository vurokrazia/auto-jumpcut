"""
Configuración del sistema de recorte automático de silencios
Ajusta estos parámetros según las necesidades de tu video
"""

# ============================================
# PARÁMETROS DE DETECCIÓN DE SILENCIOS
# ============================================

# Umbral de silencio en dBFS (decibelios Full Scale)
# Valores más negativos = más estricto (solo silencio muy bajo)
# Valores recomendados: -60 (muy estricto) a -20 (muy permisivo)
# Default: -40 dBFS (buen balance para la mayoría de videos)
SILENCE_THRESH = -40

# Duración mínima de silencio a detectar (en milisegundos)
# Pausas más cortas que este valor NO se considerarán silencio
# Valores recomendados: 300-1000 ms
# Default: 500 ms (0.5 segundos)
MIN_SILENCE_LEN = 500

# ============================================
# PARÁMETRO DE "BASURA" (NATURALIDAD)
# ============================================

# Porcentaje de silencio a conservar (0-100)
# 0% = eliminar TODO el silencio (puede sonar robótico)
# 10% = conservar 10% de cada pausa (recomendado)
# 25% = conservar 25% de cada pausa (más natural)
# 100% = no cortar nada
SILENCE_RETENTION = 10

# Duración mínima de silencio a conservar (en segundos)
# Incluso con retention bajo, siempre dejar al menos este tiempo
# Ayuda a evitar cortes demasiado abruptos
MIN_RETENTION_DURATION = 0.1

# ============================================
# CONFIGURACIÓN DE SALIDA
# ============================================

# Formato de salida del video
# Opciones: 'same' (mantener formato original), 'mp4', 'mov', 'mkv'
OUTPUT_FORMAT = 'same'

# Calidad de salida
# Opciones: 'same' (mantener calidad original), 'high', 'medium', 'low', o bitrate específico
OUTPUT_QUALITY = 'same'

# Codec de video (None = mantener original)
# Opciones: None, 'libx264', 'libx265', 'libvpx-vp9'
VIDEO_CODEC = None

# Codec de audio (None = mantener original)
# Opciones: None, 'aac', 'mp3', 'libvorbis'
AUDIO_CODEC = None

# ============================================
# RUTAS DE DIRECTORIOS
# ============================================

INPUT_DIR = "input"
OUTPUT_DIR = "output"
TEMP_DIR = "temp"
LOGS_DIR = "logs"

# ============================================
# CONFIGURACIÓN AVANZADA
# ============================================

# Frame size para análisis de audio (en milisegundos)
# Más pequeño = más preciso pero más lento
FRAME_SIZE = 100

# Mostrar barras de progreso
SHOW_PROGRESS = True

# Guardar audio extraído temporalmente
KEEP_TEMP_AUDIO = False

# Agregar metadatos al video de salida
EMBED_METADATA = True

# Nivel de logging
# Opciones: 'DEBUG', 'INFO', 'WARNING', 'ERROR'
LOG_LEVEL = 'INFO'
