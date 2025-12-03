"""
Fase 1: Extracción de Audio y Metadatos
Separa la pista de audio del video y lee información del archivo
"""

import os
from moviepy.editor import VideoFileClip
from pathlib import Path
import json
import config


def get_video_metadata(video_path):
    """
    Extrae metadatos del video (resolución, fps, duración, codec, etc.)

    Args:
        video_path (str): Ruta al archivo de video

    Returns:
        dict: Diccionario con metadatos del video
    """
    print(f"📊 Leyendo metadatos de: {video_path}")

    try:
        video = VideoFileClip(video_path)

        metadata = {
            "archivo": os.path.basename(video_path),
            "ruta_completa": video_path,
            "duracion_segundos": video.duration,
            "duracion_formateada": format_duration(video.duration),
            "fps": video.fps,
            "resolucion": {
                "ancho": video.w,
                "alto": video.h
            },
            "tiene_audio": video.audio is not None,
            "formato": Path(video_path).suffix.lower()
        }

        video.close()

        print(f"✅ Metadatos obtenidos:")
        print(f"   - Duración: {metadata['duracion_formateada']}")
        print(f"   - Resolución: {metadata['resolucion']['ancho']}x{metadata['resolucion']['alto']}")
        print(f"   - FPS: {metadata['fps']}")
        print(f"   - Formato: {metadata['formato']}")

        return metadata

    except Exception as e:
        print(f"❌ Error al leer metadatos: {e}")
        raise


def extract_audio(video_path, output_audio_path=None):
    """
    Extrae la pista de audio del video y la guarda como archivo WAV

    Args:
        video_path (str): Ruta al archivo de video
        output_audio_path (str, optional): Ruta de salida para el audio.
                                           Si es None, se genera automáticamente en temp/

    Returns:
        str: Ruta al archivo de audio extraído
    """
    print(f"🎵 Extrayendo audio de: {video_path}")

    try:
        # Generar ruta de salida si no se especifica
        if output_audio_path is None:
            video_name = Path(video_path).stem
            output_audio_path = os.path.join(config.TEMP_DIR, f"{video_name}_audio.wav")

        # Cargar video
        video = VideoFileClip(video_path)

        # Verificar que tenga audio
        if video.audio is None:
            video.close()
            raise ValueError("❌ El video no tiene pista de audio")

        # Extraer audio
        audio = video.audio
        audio.write_audiofile(output_audio_path,
                            codec='pcm_s16le',  # WAV sin compresión
                            verbose=False,
                            logger=None)

        video.close()

        print(f"✅ Audio extraído exitosamente: {output_audio_path}")
        return output_audio_path

    except Exception as e:
        print(f"❌ Error al extraer audio: {e}")
        raise


def format_duration(seconds):
    """
    Formatea segundos a HH:MM:SS.mmm

    Args:
        seconds (float): Duración en segundos

    Returns:
        str: Duración formateada
    """
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millisecs = int((seconds % 1) * 1000)

    return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millisecs:03d}"


def save_metadata(metadata, output_path):
    """
    Guarda los metadatos en un archivo JSON

    Args:
        metadata (dict): Diccionario con metadatos
        output_path (str): Ruta del archivo JSON de salida
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)
        print(f"✅ Metadatos guardados en: {output_path}")
    except Exception as e:
        print(f"⚠️ Error al guardar metadatos: {e}")


# Función de prueba
if __name__ == "__main__":
    # Ejemplo de uso
    test_video = "input/test.mov"  # Cambiar por tu video de prueba

    if os.path.exists(test_video):
        # Extraer metadatos
        metadata = get_video_metadata(test_video)

        # Extraer audio
        audio_path = extract_audio(test_video)

        # Guardar metadatos
        save_metadata(metadata, "logs/test_metadata.json")

        print("\n✅ Fase 1 completada exitosamente")
    else:
        print(f"⚠️ No se encontró el video de prueba: {test_video}")
        print("💡 Coloca un video en la carpeta 'input/' para probar")
