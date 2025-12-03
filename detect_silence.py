"""
Fase 2: Análisis de Audio y Detección de Silencios
Detecta segmentos de silencio y genera lista de intervalos con voz
"""

from pydub import AudioSegment
from pydub.silence import detect_silence, detect_nonsilent
import config


def detect_silence_segments(audio_path, silence_thresh=None, min_silence_len=None):
    """
    Detecta todos los segmentos de silencio en el audio

    Args:
        audio_path (str): Ruta al archivo de audio
        silence_thresh (int, optional): Umbral de silencio en dBFS. Default: config.SILENCE_THRESH
        min_silence_len (int, optional): Duración mínima de silencio en ms. Default: config.MIN_SILENCE_LEN

    Returns:
        list: Lista de tuplas [(start_ms, end_ms), ...] con segmentos silenciosos
    """
    # Usar valores de config si no se especifican
    if silence_thresh is None:
        silence_thresh = config.SILENCE_THRESH
    if min_silence_len is None:
        min_silence_len = config.MIN_SILENCE_LEN

    print(f"🔍 Analizando audio: {audio_path}")
    print(f"   - Umbral de silencio: {silence_thresh} dBFS")
    print(f"   - Duración mínima: {min_silence_len} ms")

    try:
        # Cargar audio
        audio = AudioSegment.from_file(audio_path)
        print(f"   - Duración del audio: {len(audio) / 1000:.2f} segundos")

        # Detectar silencios
        silence_segments = detect_silence(
            audio,
            min_silence_len=min_silence_len,
            silence_thresh=silence_thresh,
            seek_step=config.FRAME_SIZE
        )

        print(f"✅ Detectados {len(silence_segments)} segmentos de silencio")

        # Convertir a segundos para mejor legibilidad
        silence_segments_sec = [(start / 1000, end / 1000) for start, end in silence_segments]

        # Mostrar primeros segmentos detectados
        if silence_segments_sec:
            print(f"   Primeros segmentos detectados:")
            for i, (start, end) in enumerate(silence_segments_sec[:5]):
                duration = end - start
                print(f"   - Silencio {i+1}: {start:.2f}s - {end:.2f}s (duración: {duration:.2f}s)")
            if len(silence_segments_sec) > 5:
                print(f"   ... y {len(silence_segments_sec) - 5} más")

        return silence_segments

    except Exception as e:
        print(f"❌ Error al detectar silencios: {e}")
        raise


def get_voice_segments(audio_path, silence_thresh=None, min_silence_len=None):
    """
    Detecta segmentos con VOZ (inverso de los silencios)

    Args:
        audio_path (str): Ruta al archivo de audio
        silence_thresh (int, optional): Umbral de silencio en dBFS
        min_silence_len (int, optional): Duración mínima de silencio en ms

    Returns:
        list: Lista de tuplas [(start_ms, end_ms), ...] con segmentos de voz
    """
    # Usar valores de config si no se especifican
    if silence_thresh is None:
        silence_thresh = config.SILENCE_THRESH
    if min_silence_len is None:
        min_silence_len = config.MIN_SILENCE_LEN

    print(f"🎤 Detectando segmentos de voz...")

    try:
        # Cargar audio
        audio = AudioSegment.from_file(audio_path)

        # Detectar segmentos NO silenciosos (voz)
        voice_segments = detect_nonsilent(
            audio,
            min_silence_len=min_silence_len,
            silence_thresh=silence_thresh,
            seek_step=config.FRAME_SIZE
        )

        print(f"✅ Detectados {len(voice_segments)} segmentos de voz")

        # Convertir a segundos
        voice_segments_sec = [(start / 1000, end / 1000) for start, end in voice_segments]

        # Calcular duración total de voz
        total_voice_duration = sum(end - start for start, end in voice_segments_sec)
        total_duration = len(audio) / 1000
        voice_percentage = (total_voice_duration / total_duration) * 100

        print(f"   - Duración total de voz: {total_voice_duration:.2f}s")
        print(f"   - Porcentaje de voz: {voice_percentage:.1f}%")
        print(f"   - Tiempo a eliminar: {total_duration - total_voice_duration:.2f}s ({100 - voice_percentage:.1f}%)")

        return voice_segments

    except Exception as e:
        print(f"❌ Error al detectar segmentos de voz: {e}")
        raise


def apply_retention(silence_segments, retention_percent=None, min_retention=None):
    """
    Aplica el parámetro de "porcentaje de basura" a los segmentos de silencio
    Conserva un porcentaje de cada silencio para naturalidad

    Args:
        silence_segments (list): Lista de tuplas [(start_ms, end_ms), ...] de silencios
        retention_percent (int, optional): Porcentaje de silencio a conservar (0-100)
        min_retention (float, optional): Duración mínima a conservar en segundos

    Returns:
        list: Lista de segmentos de silencio AJUSTADOS [(start_ms, end_ms), ...]
    """
    if retention_percent is None:
        retention_percent = config.SILENCE_RETENTION
    if min_retention is None:
        min_retention = config.MIN_RETENTION_DURATION

    print(f"⚙️ Aplicando retención de silencio: {retention_percent}%")

    adjusted_segments = []

    for start_ms, end_ms in silence_segments:
        duration_ms = end_ms - start_ms
        duration_sec = duration_ms / 1000

        # Calcular cuánto silencio conservar
        retention_duration_sec = max(
            duration_sec * (retention_percent / 100),  # Porcentaje del silencio
            min_retention  # Mínimo a conservar
        )

        # Si el silencio es menor que el mínimo, conservarlo completo
        if duration_sec <= min_retention:
            adjusted_segments.append((start_ms, end_ms))
        else:
            # Conservar una porción al inicio del silencio
            retention_duration_ms = retention_duration_sec * 1000
            adjusted_end = start_ms + retention_duration_ms
            adjusted_segments.append((start_ms, adjusted_end))

    # Calcular tiempo total conservado
    total_retained = sum((end - start) / 1000 for start, end in adjusted_segments)
    original_silence = sum((end - start) / 1000 for start, end in silence_segments)

    print(f"   - Silencio original: {original_silence:.2f}s")
    print(f"   - Silencio conservado: {total_retained:.2f}s")
    print(f"   - Silencio eliminado: {original_silence - total_retained:.2f}s")

    return adjusted_segments


def build_segments_to_keep(audio_path, silence_thresh=None, min_silence_len=None,
                           retention_percent=None):
    """
    Construye la lista final de segmentos a CONSERVAR en el video
    (combina detección de voz + aplicación de retención)

    Args:
        audio_path (str): Ruta al archivo de audio
        silence_thresh (int, optional): Umbral de silencio en dBFS
        min_silence_len (int, optional): Duración mínima de silencio en ms
        retention_percent (int, optional): Porcentaje de silencio a conservar

    Returns:
        list: Lista de tuplas [(start_sec, end_sec), ...] con segmentos a mantener
    """
    print("\n🧠 Construyendo pila de segmentos a conservar...")

    # Detectar segmentos de voz
    voice_segments = get_voice_segments(audio_path, silence_thresh, min_silence_len)

    # Detectar silencios
    silence_segments = detect_silence_segments(audio_path, silence_thresh, min_silence_len)

    # Aplicar retención a los silencios
    if retention_percent is None:
        retention_percent = config.SILENCE_RETENTION

    adjusted_silence = apply_retention(silence_segments, retention_percent)

    # Combinar: voz completa + silencios ajustados
    all_segments = voice_segments + adjusted_silence

    # Ordenar por tiempo de inicio
    all_segments.sort(key=lambda x: x[0])

    # Convertir a segundos
    segments_to_keep = [(start / 1000, end / 1000) for start, end in all_segments]

    # Fusionar segmentos que se solapan o están muy cerca
    segments_to_keep = merge_overlapping_segments(segments_to_keep)

    print(f"✅ Pila construida: {len(segments_to_keep)} segmentos a conservar")

    return segments_to_keep


def merge_overlapping_segments(segments, min_gap=0.05):
    """
    Fusiona segmentos que se solapan o están muy cerca entre sí

    Args:
        segments (list): Lista de tuplas [(start, end), ...]
        min_gap (float): Gap mínimo entre segmentos (en segundos)

    Returns:
        list: Lista de segmentos fusionados
    """
    if not segments:
        return []

    # Ordenar por inicio
    segments = sorted(segments, key=lambda x: x[0])

    merged = [segments[0]]

    for current_start, current_end in segments[1:]:
        last_start, last_end = merged[-1]

        # Si el segmento actual solapa o está muy cerca del anterior, fusionar
        if current_start <= last_end + min_gap:
            merged[-1] = (last_start, max(last_end, current_end))
        else:
            merged.append((current_start, current_end))

    return merged


# Función de prueba
if __name__ == "__main__":
    import os

    test_audio = "temp/test_audio.wav"  # Cambiar por tu audio de prueba

    if os.path.exists(test_audio):
        print("=" * 60)
        print("PRUEBA DE DETECCIÓN DE SILENCIOS")
        print("=" * 60)

        # Construir segmentos finales
        segments = build_segments_to_keep(test_audio)

        print(f"\n📊 Resumen de segmentos a conservar:")
        total_duration = 0
        for i, (start, end) in enumerate(segments[:10]):
            duration = end - start
            total_duration += duration
            print(f"   Segmento {i+1}: {start:.2f}s - {end:.2f}s (duración: {duration:.2f}s)")

        if len(segments) > 10:
            remaining_duration = sum(end - start for start, end in segments[10:])
            print(f"   ... y {len(segments) - 10} segmentos más ({remaining_duration:.2f}s)")

        print(f"\n✅ Fase 2 completada exitosamente")
    else:
        print(f"⚠️ No se encontró el archivo de audio: {test_audio}")
        print("💡 Ejecuta extract_audio.py primero")
