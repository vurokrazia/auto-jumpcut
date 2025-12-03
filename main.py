"""
Script Principal - Recorte Automático de Silencios en Video
Integra todas las fases del proceso
"""

import os
import sys
import argparse
from pathlib import Path

# Importar módulos del proyecto
import config
from extract_audio import extract_audio, get_video_metadata
from detect_silence import build_segments_to_keep, detect_silence_segments
from cut_video import cut_video
from export_metadata import export_metadata, export_text_log, print_summary


def process_video(video_path, silence_thresh=None, min_silence_len=None,
                 retention_percent=None, output_path=None):
    """
    Procesa un video completo: extrae audio, detecta silencios, recorta y exporta

    Args:
        video_path (str): Ruta al video de entrada
        silence_thresh (int, optional): Umbral de silencio en dBFS
        min_silence_len (int, optional): Duración mínima de silencio en ms
        retention_percent (int, optional): Porcentaje de silencio a conservar
        output_path (str, optional): Ruta del video de salida

    Returns:
        dict: Información del proceso
    """
    print("\n" + "=" * 80)
    print("🎬 RECORTE AUTOMÁTICO DE SILENCIOS EN VIDEO")
    print("=" * 80)
    print(f"\n📁 Video de entrada: {video_path}\n")

    # Validar que el archivo existe
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"❌ No se encontró el archivo: {video_path}")

    # Usar valores de config si no se especifican
    if silence_thresh is None:
        silence_thresh = config.SILENCE_THRESH
    if min_silence_len is None:
        min_silence_len = config.MIN_SILENCE_LEN
    if retention_percent is None:
        retention_percent = config.SILENCE_RETENTION

    # Configuración utilizada
    config_used = {
        'silence_thresh': silence_thresh,
        'min_silence_len': min_silence_len,
        'silence_retention': retention_percent
    }

    print(f"⚙️  Configuración:")
    print(f"   - Umbral de silencio: {silence_thresh} dBFS")
    print(f"   - Duración mínima silencio: {min_silence_len} ms")
    print(f"   - Retención de silencio: {retention_percent}%")
    print()

    try:
        # ====================================================================
        # FASE 1: EXTRACCIÓN DE AUDIO Y METADATOS
        # ====================================================================
        print("=" * 80)
        print("FASE 1: EXTRACCIÓN DE AUDIO Y METADATOS")
        print("=" * 80)

        # Extraer metadatos del video
        video_metadata = get_video_metadata(video_path)

        # Extraer audio
        audio_path = extract_audio(video_path)

        print("\n✅ Fase 1 completada\n")

        # ====================================================================
        # FASE 2: ANÁLISIS DE AUDIO Y DETECCIÓN DE SILENCIOS
        # ====================================================================
        print("=" * 80)
        print("FASE 2: ANÁLISIS DE AUDIO Y DETECCIÓN DE SILENCIOS")
        print("=" * 80)

        # Detectar segmentos de silencio
        silence_segments = detect_silence_segments(
            audio_path,
            silence_thresh=silence_thresh,
            min_silence_len=min_silence_len
        )

        # Construir lista de segmentos a conservar
        segments_to_keep = build_segments_to_keep(
            audio_path,
            silence_thresh=silence_thresh,
            min_silence_len=min_silence_len,
            retention_percent=retention_percent
        )

        print("\n✅ Fase 2 completada\n")

        # ====================================================================
        # FASE 3: CONSTRUCCIÓN DE PILA (ya incluida en Fase 2)
        # ====================================================================

        # ====================================================================
        # FASE 4: EDICIÓN Y CORTE DE VIDEO
        # ====================================================================
        print("=" * 80)
        print("FASE 4: EDICIÓN Y CORTE DE VIDEO")
        print("=" * 80)

        # Recortar video
        output_video_path = cut_video(video_path, segments_to_keep, output_path)

        print("\n✅ Fase 4 completada\n")

        # ====================================================================
        # FASE 5: EXPORTACIÓN DE METADATOS
        # ====================================================================
        print("=" * 80)
        print("FASE 5: EXPORTACIÓN DE METADATOS")
        print("=" * 80)

        # Calcular segmentos eliminados (todos los silencios detectados)
        # Convertir a segundos
        silence_segments_sec = [(start / 1000, end / 1000) for start, end in silence_segments]

        # Exportar metadatos JSON
        json_path = export_metadata(
            video_metadata,
            segments_to_keep,
            silence_segments_sec,
            output_video_path,
            config_used
        )

        # Exportar log de texto
        txt_path = export_text_log(
            video_metadata,
            segments_to_keep,
            silence_segments_sec,
            output_video_path,
            config_used
        )

        # Imprimir resumen
        print_summary(video_metadata, segments_to_keep, silence_segments_sec)

        print("\n✅ Fase 5 completada\n")

        # ====================================================================
        # LIMPIEZA (opcional)
        # ====================================================================
        if not config.KEEP_TEMP_AUDIO:
            try:
                os.remove(audio_path)
                print(f"🧹 Archivo temporal eliminado: {audio_path}")
            except Exception as e:
                print(f"⚠️ No se pudo eliminar archivo temporal: {e}")

        # ====================================================================
        # RESUMEN FINAL
        # ====================================================================
        print("\n" + "=" * 80)
        print("✅ PROCESO COMPLETADO EXITOSAMENTE")
        print("=" * 80)
        print(f"\n📁 Archivos generados:")
        print(f"   🎬 Video: {output_video_path}")
        print(f"   📄 JSON:  {json_path}")
        print(f"   📝 Log:   {txt_path}")
        print("\n" + "=" * 80 + "\n")

        return {
            'video_output': output_video_path,
            'json_output': json_path,
            'log_output': txt_path,
            'video_metadata': video_metadata,
            'segments_kept': segments_to_keep,
            'segments_removed': silence_segments_sec
        }

    except Exception as e:
        print(f"\n❌ ERROR EN EL PROCESO: {e}")
        raise


def main():
    """
    Función principal con interfaz de línea de comandos
    """
    parser = argparse.ArgumentParser(
        description='Recorte automático de silencios en videos',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python main.py video.mov
  python main.py video.mp4 -t -45 -m 1000 -r 15
  python main.py video.mkv -o output/mi_video_editado.mp4

Para más información, consulta PLAN_PROYECTO.md
        """
    )

    parser.add_argument(
        'video',
        type=str,
        help='Ruta al archivo de video de entrada'
    )

    parser.add_argument(
        '-t', '--threshold',
        type=int,
        default=None,
        help=f'Umbral de silencio en dBFS (default: {config.SILENCE_THRESH})'
    )

    parser.add_argument(
        '-m', '--min-silence',
        type=int,
        default=None,
        help=f'Duración mínima de silencio en ms (default: {config.MIN_SILENCE_LEN})'
    )

    parser.add_argument(
        '-r', '--retention',
        type=int,
        default=None,
        help=f'Porcentaje de silencio a conservar 0-100 (default: {config.SILENCE_RETENTION})'
    )

    parser.add_argument(
        '-o', '--output',
        type=str,
        default=None,
        help='Ruta del video de salida (default: auto-generado en output/)'
    )

    args = parser.parse_args()

    # Procesar video
    try:
        result = process_video(
            video_path=args.video,
            silence_thresh=args.threshold,
            min_silence_len=args.min_silence,
            retention_percent=args.retention,
            output_path=args.output
        )

        return 0

    except Exception as e:
        print(f"\n❌ El proceso falló: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
