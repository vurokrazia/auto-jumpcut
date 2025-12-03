"""
Fase 5: Exportación de Metadatos y Logs
Genera archivos JSON y de texto con información del proceso
"""

import json
import os
from datetime import datetime
from pathlib import Path
import config


def export_metadata(video_metadata, segments_kept, segments_removed, output_video_path,
                   config_used, output_json_path=None):
    """
    Exporta metadatos completos del proceso a un archivo JSON

    Args:
        video_metadata (dict): Metadatos del video original
        segments_kept (list): Lista de segmentos conservados [(start, end), ...]
        segments_removed (list): Lista de segmentos eliminados [(start, end), ...]
        output_video_path (str): Ruta al video procesado
        config_used (dict): Configuración utilizada
        output_json_path (str, optional): Ruta del archivo JSON. Si es None, se genera automáticamente

    Returns:
        str: Ruta al archivo JSON generado
    """
    print(f"\n📝 Generando metadatos del proceso...")

    # Generar ruta de salida si no se especifica
    if output_json_path is None:
        video_name = Path(output_video_path).stem
        output_json_path = os.path.join(config.LOGS_DIR, f"{video_name}_metadata.json")

    # Calcular estadísticas
    original_duration = video_metadata.get('duracion_segundos', 0)

    kept_duration = sum(end - start for start, end in segments_kept)
    removed_duration = sum(end - start for start, end in segments_removed)

    reduction_percentage = (removed_duration / original_duration * 100) if original_duration > 0 else 0

    # Construir estructura de metadatos
    metadata = {
        "proceso": {
            "fecha_procesamiento": datetime.now().isoformat(),
            "version": "1.0.0",
            "descripcion": "Video procesado automáticamente para eliminar silencios"
        },
        "video_original": {
            "archivo": video_metadata.get('archivo', ''),
            "ruta": video_metadata.get('ruta_completa', ''),
            "duracion_segundos": original_duration,
            "duracion_formateada": format_duration(original_duration),
            "resolucion": video_metadata.get('resolucion', {}),
            "fps": video_metadata.get('fps', 0),
            "formato": video_metadata.get('formato', '')
        },
        "video_procesado": {
            "archivo": os.path.basename(output_video_path),
            "ruta": output_video_path,
            "duracion_segundos": kept_duration,
            "duracion_formateada": format_duration(kept_duration)
        },
        "estadisticas": {
            "tiempo_total_original": format_duration(original_duration),
            "tiempo_total_final": format_duration(kept_duration),
            "tiempo_eliminado": format_duration(removed_duration),
            "reduccion_porcentaje": round(reduction_percentage, 2),
            "numero_segmentos_conservados": len(segments_kept),
            "numero_segmentos_eliminados": len(segments_removed)
        },
        "configuracion_utilizada": config_used,
        "segmentos_conservados": [
            {
                "inicio": format_duration(start),
                "fin": format_duration(end),
                "duracion": format_duration(end - start),
                "inicio_segundos": round(start, 3),
                "fin_segundos": round(end, 3)
            }
            for start, end in segments_kept
        ],
        "segmentos_eliminados": [
            {
                "inicio": format_duration(start),
                "fin": format_duration(end),
                "duracion": format_duration(end - start),
                "inicio_segundos": round(start, 3),
                "fin_segundos": round(end, 3)
            }
            for start, end in segments_removed
        ]
    }

    # Guardar JSON
    try:
        with open(output_json_path, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)

        print(f"✅ Metadatos JSON guardados: {output_json_path}")
        return output_json_path

    except Exception as e:
        print(f"❌ Error al guardar metadatos JSON: {e}")
        raise


def export_text_log(video_metadata, segments_kept, segments_removed, output_video_path,
                   config_used, output_txt_path=None):
    """
    Exporta un log de texto legible con el resumen del proceso

    Args:
        video_metadata (dict): Metadatos del video original
        segments_kept (list): Segmentos conservados
        segments_removed (list): Segmentos eliminados
        output_video_path (str): Ruta al video procesado
        config_used (dict): Configuración utilizada
        output_txt_path (str, optional): Ruta del archivo de texto

    Returns:
        str: Ruta al archivo de texto generado
    """
    # Generar ruta de salida si no se especifica
    if output_txt_path is None:
        video_name = Path(output_video_path).stem
        output_txt_path = os.path.join(config.LOGS_DIR, f"{video_name}_log.txt")

    # Calcular estadísticas
    original_duration = video_metadata.get('duracion_segundos', 0)
    kept_duration = sum(end - start for start, end in segments_kept)
    removed_duration = sum(end - start for start, end in segments_removed)
    reduction_percentage = (removed_duration / original_duration * 100) if original_duration > 0 else 0

    # Construir contenido del log
    log_lines = [
        "=" * 80,
        "REPORTE DE PROCESAMIENTO DE VIDEO - RECORTE AUTOMÁTICO DE SILENCIOS",
        "=" * 80,
        "",
        f"📅 Fecha de procesamiento: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "=" * 80,
        "VIDEO ORIGINAL",
        "=" * 80,
        f"Archivo: {video_metadata.get('archivo', 'N/A')}",
        f"Duración: {format_duration(original_duration)}",
        f"Resolución: {video_metadata.get('resolucion', {}).get('ancho', 0)}x{video_metadata.get('resolucion', {}).get('alto', 0)}",
        f"FPS: {video_metadata.get('fps', 0)}",
        f"Formato: {video_metadata.get('formato', 'N/A')}",
        "",
        "=" * 80,
        "VIDEO PROCESADO",
        "=" * 80,
        f"Archivo: {os.path.basename(output_video_path)}",
        f"Duración: {format_duration(kept_duration)}",
        "",
        "=" * 80,
        "ESTADÍSTICAS",
        "=" * 80,
        f"⏱️  Duración original:     {format_duration(original_duration)}",
        f"⏱️  Duración final:        {format_duration(kept_duration)}",
        f"🗑️  Tiempo eliminado:      {format_duration(removed_duration)}",
        f"📉 Reducción:             {reduction_percentage:.1f}%",
        f"✅ Segmentos conservados: {len(segments_kept)}",
        f"❌ Segmentos eliminados:  {len(segments_removed)}",
        "",
        "=" * 80,
        "CONFIGURACIÓN UTILIZADA",
        "=" * 80,
        f"Umbral de silencio:       {config_used.get('silence_thresh', 'N/A')} dBFS",
        f"Duración mínima silencio: {config_used.get('min_silence_len', 'N/A')} ms",
        f"Retención de silencio:    {config_used.get('silence_retention', 'N/A')}%",
        "",
        "=" * 80,
        "SEGMENTOS ELIMINADOS (SILENCIOS)",
        "=" * 80,
    ]

    # Agregar lista de segmentos eliminados
    if segments_removed:
        for i, (start, end) in enumerate(segments_removed, 1):
            duration = end - start
            log_lines.append(f"{i:3d}. {format_duration(start)} → {format_duration(end)} (duración: {format_duration(duration)})")
    else:
        log_lines.append("(No se eliminaron segmentos)")

    log_lines.extend([
        "",
        "=" * 80,
        "SEGMENTOS CONSERVADOS (VOZ/CONTENIDO)",
        "=" * 80,
    ])

    # Agregar lista de segmentos conservados (solo primeros 20 para no hacer el archivo muy largo)
    if segments_kept:
        for i, (start, end) in enumerate(segments_kept[:20], 1):
            duration = end - start
            log_lines.append(f"{i:3d}. {format_duration(start)} → {format_duration(end)} (duración: {format_duration(duration)})")

        if len(segments_kept) > 20:
            log_lines.append(f"... y {len(segments_kept) - 20} segmentos más")
    else:
        log_lines.append("(No se conservaron segmentos)")

    log_lines.extend([
        "",
        "=" * 80,
        f"✅ Proceso completado exitosamente",
        f"📁 Video guardado en: {output_video_path}",
        "=" * 80,
    ])

    # Guardar archivo
    try:
        with open(output_txt_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(log_lines))

        print(f"✅ Log de texto guardado: {output_txt_path}")
        return output_txt_path

    except Exception as e:
        print(f"❌ Error al guardar log de texto: {e}")
        raise


def format_duration(seconds):
    """
    Formatea segundos a formato HH:MM:SS.mmm

    Args:
        seconds (float): Duración en segundos

    Returns:
        str: Duración formateada
    """
    if seconds < 0:
        return "00:00:00.000"

    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millisecs = int((seconds % 1) * 1000)

    return f"{hours:02d}:{minutes:02d}:{secs:02d}.{millisecs:03d}"


def print_summary(video_metadata, segments_kept, segments_removed):
    """
    Imprime un resumen del proceso en consola

    Args:
        video_metadata (dict): Metadatos del video
        segments_kept (list): Segmentos conservados
        segments_removed (list): Segmentos eliminados
    """
    original_duration = video_metadata.get('duracion_segundos', 0)
    kept_duration = sum(end - start for start, end in segments_kept)
    removed_duration = sum(end - start for start, end in segments_removed)
    reduction_percentage = (removed_duration / original_duration * 100) if original_duration > 0 else 0

    print("\n" + "=" * 60)
    print("📊 RESUMEN DEL PROCESAMIENTO")
    print("=" * 60)
    print(f"⏱️  Duración original:     {format_duration(original_duration)}")
    print(f"⏱️  Duración final:        {format_duration(kept_duration)}")
    print(f"🗑️  Tiempo eliminado:      {format_duration(removed_duration)}")
    print(f"📉 Reducción:             {reduction_percentage:.1f}%")
    print(f"✅ Segmentos conservados: {len(segments_kept)}")
    print(f"❌ Segmentos eliminados:  {len(segments_removed)}")
    print("=" * 60)


# Función de prueba
if __name__ == "__main__":
    # Datos de ejemplo
    test_metadata = {
        'archivo': 'test.mov',
        'ruta_completa': 'input/test.mov',
        'duracion_segundos': 120.5,
        'resolucion': {'ancho': 1920, 'alto': 1080},
        'fps': 30,
        'formato': '.mov'
    }

    test_segments_kept = [
        (2.0, 5.0),
        (6.0, 10.0),
        (12.0, 15.0)
    ]

    test_segments_removed = [
        (0.0, 2.0),
        (5.0, 6.0),
        (10.0, 12.0),
        (15.0, 120.5)
    ]

    test_config = {
        'silence_thresh': -40,
        'min_silence_len': 500,
        'silence_retention': 10
    }

    print("=" * 60)
    print("PRUEBA DE EXPORTACIÓN DE METADATOS")
    print("=" * 60)

    # Exportar JSON
    json_path = export_metadata(
        test_metadata,
        test_segments_kept,
        test_segments_removed,
        "output/test_clean.mov",
        test_config
    )

    # Exportar log de texto
    txt_path = export_text_log(
        test_metadata,
        test_segments_kept,
        test_segments_removed,
        "output/test_clean.mov",
        test_config
    )

    # Imprimir resumen
    print_summary(test_metadata, test_segments_kept, test_segments_removed)

    print(f"\n✅ Fase 5 completada exitosamente")
