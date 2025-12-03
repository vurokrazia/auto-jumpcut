#!/bin/bash

echo "========================================"
echo "Auto Jumpcut - Instalación"
echo "========================================"
echo ""

# Verificar Python
echo "Verificando Python..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 no está instalado"
    echo "Instala Python3 primero:"
    echo "  - Ubuntu/Debian: sudo apt install python3 python3-pip python3-venv"
    echo "  - macOS: brew install python3"
    echo "  - Fedora: sudo dnf install python3"
    exit 1
fi

echo "[OK] Python instalado: $(python3 --version)"
echo ""

# Verificar FFmpeg
echo "Verificando FFmpeg..."
if ! command -v ffmpeg &> /dev/null; then
    echo "ADVERTENCIA: FFmpeg no está instalado"
    echo "Instala FFmpeg primero:"
    echo "  - Ubuntu/Debian: sudo apt install ffmpeg"
    echo "  - macOS: brew install ffmpeg"
    echo "  - Fedora: sudo dnf install ffmpeg"
    echo ""
    read -p "¿Continuar sin FFmpeg? (y/n) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo "[OK] FFmpeg instalado"
fi
echo ""

# Crear entorno virtual
echo "Creando entorno virtual..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: No se pudo crear entorno virtual"
    exit 1
fi

echo "[OK] Entorno virtual creado"
echo ""

# Activar entorno virtual
echo "Activando entorno virtual..."
source venv/bin/activate

# Actualizar pip
echo "Actualizando pip..."
pip install --upgrade pip

# Instalar dependencias
echo ""
echo "Instalando dependencias..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "ERROR: No se pudieron instalar las dependencias"
    exit 1
fi

echo ""
echo "========================================"
echo "¡Instalación completada exitosamente!"
echo "========================================"
echo ""
echo "Para usar el programa:"
echo "  1. Activa el entorno: source venv/bin/activate"
echo "  2. Ejecuta: python main.py input/tu_video.mov"
echo ""
echo "Consulta README.md para más información"
echo ""
