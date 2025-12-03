"""
Fase 4: Edición y Corte de Video
Recorta el video según los segmentos detectados y los une
"""

from moviepy.editor import VideoFileClip, concatenate_videoclips
from pathlib import Path
import os
import config


def cut_video(video_path, segments_to_keep, output_path=None):
    """
    Recorta el video manteniendo solo los segmentos especificados

    Args:
        video_path (str): Ruta al video original
        segments_to_keep (list): Lista de tuplas [(start_sec, end_sec), ...] a conservar
        output_path (str, optional): Ruta del video de salida. Si es None, se genera automáticamente

    Returns:
        str: Ruta al video procesado
    """
    print(f"\n✂️ Recortando video: {video_path}")
    print(f"   - Segmentos a conservar: {len(segments_to_keep)}")

    try:
        # Generar ruta de salida si no se especifica
        if output_path is None:
            video_name = Path(video_path).stem
            video_ext = Path(video_path).suffix

            # Determinar formato de salida
            if config.OUTPUT_FORMAT == 'same':
                output_ext = video_ext
            else:
                output_ext = f".{config.OUTPUT_FORMAT}"

            output_path = os.path.join(config.OUTPUT_DIR, f"{video_name}_clean{output_ext}")

        # Cargar video original
        print(f"📂 Cargando video original...")
        video = VideoFileClip(video_path)
        original_duration = video.duration

        print(f"   - Duración original: {format_time(original_duration)}")

        # Extraer subclips para cada segmento
        print(f"🎬 Extrayendo {len(segments_to_keep)} subclips...")
        clips = []

        for i, (start, end) in enumerate(segments_to_keep):
            # Asegurar que no excedemos la duración del video
            start = max(0, start)
            end = min(end, original_duration)

            if end > start:  # Solo agregar si el segmento es válido
                try:
                    subclip = video.subclip(start, end)
                    clips.append(subclip)

                    if config.SHOW_PROGRESS and (i + 1) % 10 == 0:
                        print(f"   ✓ Procesados {i + 1}/{len(segments_to_keep)} subclips")

                except Exception as e:
                    print(f"   ⚠️ Error en subclip {i+1} ({start:.2f}s - {end:.2f}s): {e}")
                    continue

        if not clips:
            raise ValueError("❌ No se pudieron generar clips válidos")

        print(f"✅ {len(clips)} subclips extraídos exitosamente")

        # Concatenar todos los clips
        print(f"🔗 Concatenando clips...")
        final_video = concatenate_videoclips(clips, method="compose")
        final_duration = final_video.duration

        print(f"   - Duración final: {format_time(final_duration)}")
        print(f"   - Tiempo eliminado: {format_time(original_duration - final_duration)}")
        print(f"   - Reducción: {((original_duration - final_duration) / original_duration * 100):.1f}%")

        # Configurar parámetros de exportación
        export_params = get_export_params(video_path)

        # Exportar video final
        print(f"💾 Exportando video final: {output_path}")
        final_video.write_videofile(
            output_path,
            codec=export_params['video_codec'],
            audio_codec=export_params['audio_codec'],
            bitrate=export_params['bitrate'],
            preset=export_params['preset'],
            verbose=False,
            logger=None
        )

        # Cerrar todos los clips
        video.close()
        final_video.close()
        for clip in clips:
            clip.close()

        print(f"✅ Video procesado exitosamente: {output_path}")

        return output_path

    except Exception as e:
        print(f"❌ Error al procesar video: {e}")
        raise


def get_export_params(video_path):
    """
    Determina los parámetros de exportación basados en la configuración

    Args:
        video_path (str): Ruta al video original

    Returns:
        dict: Diccionario con parámetros de exportación
    """
    params = {
        'video_codec': config.VIDEO_CODEC or 'libx264',
        'audio_codec': config.AUDIO_CODEC or 'aac',
        'bitrate': None,
        'preset': 'medium'
    }

    # Ajustar calidad
    if config.OUTPUT_QUALITY == 'high':
        params['bitrate'] = '8000k'
        params['preset'] = 'slow'
    elif config.OUTPUT_QUALITY == 'medium':
        params['bitrate'] = '4000k'
        params['preset'] = 'medium'
    elif config.OUTPUT_QUALITY == 'low':
        params['bitrate'] = '2000k'
        params['preset'] = 'fast'
    # Si es 'same', dejamos bitrate en None para que MoviePy use valores razonables

    return params


def format_time(seconds):
    """
    Formatea segundos a formato legible HH:MM:SS

    Args:
        seconds (float): Tiempo en segundos

    Returns:
        str: Tiempo formateado
    """
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)

    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes:02d}:{secs:02d}"


def quick_cut_video(video_path, segments_to_keep, output_path=None):
    """
    Versión rápida de corte usando FFmpeg directamente (experimental)
    Más rápido pero puede tener issues con ciertos codecs

    Args:
        video_path (str): Ruta al video original
        segments_to_keep (list): Lista de segmentos [(start, end), ...]
        output_path (str, optional): Ruta de salida

    Returns:
        str: Ruta al video procesado
    """
    # TODO: Implementar versión con FFmpeg para mayor velocidad
    # Por ahora, usar la versión con MoviePy
    return cut_video(video_path, segments_to_keep, output_path)


# Función de prueba
if __name__ == "__main__":
    import os

    test_video = "input/test.mov"
    test_segments = [
        (2.0, 5.0),   # Conservar de 2s a 5s
        (6.0, 10.0),  # Conservar de 6s a 10s
        (12.0, 15.0)  # Conservar de 12s a 15s
    ]

    if os.path.exists(test_video):
        print("=" * 60)
        print("PRUEBA DE CORTE DE VIDEO")
        print("=" * 60)

        output = cut_video(test_video, test_segments)

        print(f"\n✅ Fase 4 completada exitosamente")
        print(f"📁 Video guardado en: {output}")
    else:
        print(f"⚠️ No se encontró el video de prueba: {test_video}")
        print("💡 Coloca un video en la carpeta 'input/' para probar")
