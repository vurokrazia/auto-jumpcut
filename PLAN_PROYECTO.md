# 🎬 Proyecto: Recorte Automático de Silencios en Video

## 📋 Resumen Ejecutivo

Desarrollaré un programa en Python que automáticamente detecta y elimina silencios/pausas de videos para crear versiones más dinámicas y fluidas. El sistema analizará el audio, identificará segmentos sin contenido útil (silencio absoluto o ruido de fondo) y recortará el video manteniendo solo las partes con voz/contenido relevante.

### Formatos Soportados
- **Video:** MP4, MKV, AVI, **MOV (iPhone)**
- **Audio:** MP3, WAV, AAC
- **Salida:** Mismo formato del original o configurable

---

## 🛠️ Stack Tecnológico

### Lenguaje Principal
**Python 3.x** - Por su flexibilidad y ecosistema de librerías multimedia

### Librerías Clave
- **FFmpeg** - Procesamiento de video/audio (backend)
- **Pydub** - Análisis y detección de silencios
- **MoviePy** - Edición y corte de video
- **Librosa** (opcional) - Análisis avanzado de audio

---

## 🎯 Características Principales

### 1. Detección Inteligente de Silencios
- Umbral configurable en dBFS (default: -40 dB)
- Duración mínima de silencio (default: 0.5s)
- Diferencia entre silencio absoluto y ruido de fondo constante

### 2. Parámetro de "Basura" Ajustable
- Porcentaje de silencio a conservar (5%, 10%, 15%, etc.)
- Evita cortes robóticos manteniendo pausas naturales
- Balance entre fluidez y naturalidad

### 3. Preservación de Calidad
- Mantiene resolución original
- Conserva codec y bitrate del video fuente
- Sin pérdida perceptible de calidad

### 4. Metadatos y Logs
- Registro JSON de segmentos eliminados
- Timestamps de inicio/fin de cada corte
- Metadatos incrustados en el video de salida

---

## 📐 Plan de Desarrollo

### **Fase 1: Preparación y Extracción** ✅
**Objetivo:** Separar audio del video y leer metadatos

**Tareas:**
- [ ] Configurar entorno Python con dependencias (FFmpeg, Pydub, MoviePy)
- [ ] Implementar carga de video (MP4, MKV, MOV)
- [ ] Extraer pista de audio usando FFmpeg: `ffmpeg -i input.mov -q:a 0 -map a audio.wav`
- [ ] Leer y almacenar metadatos del video (resolución, fps, codec, duración)

**Entregables:**
- Script `extract_audio.py`
- Función `get_video_metadata()`

---

### **Fase 2: Análisis de Audio** 🔊
**Objetivo:** Detectar segmentos de silencio y voz

**Tareas:**
- [ ] Implementar detector de silencios con Pydub
  - Parámetro: `silence_thresh` (default: -40 dBFS)
  - Parámetro: `min_silence_len` (default: 500ms)
- [ ] Calcular RMS/dBFS por frames de 100-500ms
- [ ] Detectar ruido de fondo constante (baja varianza + baja amplitud)
- [ ] Generar lista de intervalos silenciosos: `[(start1, end1), (start2, end2), ...]`
- [ ] Invertir para obtener segmentos con voz útil

**Entregables:**
- Función `detect_silence(audio_file, threshold, min_duration)`
- Función `get_voice_segments(silence_list, total_duration)`

---

### **Fase 3: Construcción de Pila de Segmentos** 📊
**Objetivo:** Aplicar porcentaje de "basura" y preparar lista de cortes

**Tareas:**
- [ ] Implementar parámetro `silence_retention` (default: 10%)
- [ ] Ajustar duración de silencios según porcentaje:
  - Si silencio = 2s y retention = 10%, dejar 0.2s
- [ ] Generar pila final de segmentos a conservar
- [ ] Validar que no haya gaps o overlaps

**Entregables:**
- Función `apply_retention(silence_list, retention_percent)`
- Estructura de datos: `segments_to_keep = [(t_start, t_end), ...]`

---

### **Fase 4: Edición de Video** ✂️
**Objetivo:** Recortar y unir clips según análisis

**Tareas:**
- [ ] Cargar video con MoviePy: `VideoFileClip("input.mov")`
- [ ] Extraer subclips por cada segmento: `clip.subclip(start, end)`
- [ ] Concatenar clips: `concatenate_videoclips(clips_list, method="compose")`
- [ ] Mantener codec/resolución original
- [ ] Exportar video final con alta calidad

**Entregables:**
- Función `cut_video(video_path, segments, output_path)`
- Video de salida: `output_clean.mp4` / `output_clean.mov`

---

### **Fase 5: Exportación y Metadatos** 📝
**Objetivo:** Guardar resultado y logs de cambios

**Tareas:**
- [ ] Generar archivo JSON con metadatos:
```json
{
  "video_original": "input.mov",
  "duracion_original": "00:05:30",
  "duracion_final": "00:03:45",
  "tiempo_eliminado": "00:01:45",
  "porcentaje_basura": 10,
  "threshold_silencio": -40,
  "segmentos_eliminados": [
    {"inicio": "00:00:00", "fin": "00:00:02.5"},
    {"inicio": "00:01:15", "fin": "00:01:18.3"}
  ]
}
```
- [ ] Incrustar metadatos en video de salida (opcional)
- [ ] Generar reporte de texto legible

**Entregables:**
- Función `export_metadata(segments, config, output_json)`
- Archivo `video_metadata.json`
- Archivo `video_log.txt`

---

### **Fase 6: Ajustes y Pruebas** 🧪
**Objetivo:** Calibrar parámetros y validar resultados

**Tareas:**
- [ ] Probar con videos de iPhone (.mov)
- [ ] Ajustar umbrales para diferentes niveles de ruido de fondo
- [ ] Testear con distintos porcentajes de basura (5%, 10%, 15%, 25%)
- [ ] Validar sincronización audio-video
- [ ] Verificar que no haya cortes abruptos o saltos visuales
- [ ] Optimizar rendimiento para videos largos

**Entregables:**
- Suite de pruebas con videos de ejemplo
- Documento de recomendaciones de parámetros
- Script principal optimizado

---

## 🚀 Flujo de Trabajo Final

```
1. Usuario proporciona video (MP4/MOV/MKV)
   ↓
2. Script extrae audio → audio.wav
   ↓
3. Analiza audio → detecta silencios
   ↓
4. Aplica porcentaje de basura → lista de segmentos
   ↓
5. Recorta video según segmentos
   ↓
6. Exporta video final + metadatos
   ↓
7. Usuario revisa resultado y ajusta parámetros si es necesario
```

---

## 📦 Estructura de Archivos del Proyecto

```
demo/
├── main.py                  # Script principal
├── extract_audio.py         # Fase 1: Extracción
├── detect_silence.py        # Fase 2: Análisis
├── cut_video.py             # Fase 4: Edición
├── export_metadata.py       # Fase 5: Logs
├── config.py                # Parámetros configurables
├── requirements.txt         # Dependencias Python
├── input/                   # Videos de entrada
├── output/                  # Videos procesados
├── temp/                    # Archivos temporales (audio extraído)
└── logs/                    # Metadatos y logs
```

---

## ⚙️ Parámetros Configurables

| Parámetro | Descripción | Default | Rango |
|-----------|-------------|---------|-------|
| `silence_thresh` | Umbral de silencio en dBFS | -40 | -60 a -20 |
| `min_silence_len` | Duración mínima de silencio (ms) | 500 | 300 - 1000 |
| `silence_retention` | % de silencio a conservar | 10% | 0% - 25% |
| `output_format` | Formato de salida | Same as input | MP4/MOV/MKV |
| `output_quality` | Bitrate de salida | Same as input | Custom |

---

## 🎓 Notas Técnicas

### Detección de Silencios
- **Silencio absoluto:** Amplitud ≈ 0
- **Ruido de fondo:** Amplitud baja + varianza baja
- **Voz:** Picos de amplitud + variaciones notorias

### Conservación de Calidad
- Usar `-c:v copy -c:a copy` en FFmpeg cuando sea posible (sin recodificación)
- Si se requiere recodificación: mantener mismo bitrate y codec
- Para iPhone MOV: típicamente H.264 video + AAC audio

### Optimizaciones
- Procesar audio en chunks para videos largos
- Usar FFmpeg directamente para mejor rendimiento en operaciones pesadas
- Cachear análisis de audio para re-procesar con diferentes parámetros

---

## 🎯 Próximos Pasos

1. **Configurar entorno de desarrollo**
   - Instalar Python 3.x
   - Instalar FFmpeg
   - Crear virtualenv e instalar dependencias

2. **Implementar Fase 1 (Extracción)**
   - Probar con video .mov de iPhone

3. **Desarrollo iterativo por fases**
   - Testear cada fase antes de continuar

4. **Ajuste fino con videos reales**
   - Calibrar parámetros según tipo de contenido

---

**Estado:** 📝 Planificación Completa - Listo para Implementación
**Última Actualización:** 2025-12-03
