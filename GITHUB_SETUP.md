# 📦 Configuración de GitHub

Guía para subir **auto-jumpcut** a GitHub.

## 🚀 Crear Repositorio en GitHub

1. Ve a https://github.com/new
2. Configura:
   - **Repository name:** `auto-jumpcut`
   - **Description:** `🎬 Automatic video silence remover - Cut dead air from videos automatically using audio analysis`
   - **Public** o **Private** (tu elección)
   - ❌ **NO** marcar "Initialize with README" (ya tenemos uno)
   - **License:** MIT (o dejar vacío, ya tenemos LICENSE)

## 📋 Comandos para Subir

### Primera vez (repositorio nuevo):

```bash
# 1. Inicializar Git en el proyecto
cd ~/ruta/a/demo  # o donde tengas el proyecto
git init

# 2. Agregar todos los archivos
git add .

# 3. Crear primer commit
git commit -m "🎬 Initial commit - Auto Jumpcut v1.0

- Automatic silence detection and removal
- Support for MOV, MP4, MKV, AVI formats
- Configurable threshold and retention parameters
- JSON and TXT metadata export
- Full documentation in Spanish and English"

# 4. Conectar con GitHub (reemplaza YOUR-USERNAME)
git remote add origin https://github.com/YOUR-USERNAME/auto-jumpcut.git

# 5. Crear rama main
git branch -M main

# 6. Subir a GitHub
git push -u origin main
```

### Si ya tienes el repo creado:

```bash
# Si creaste el repo con README, primero hacer pull
git pull origin main --allow-unrelated-histories

# Luego push
git push -u origin main
```

## 🏷️ Tags y Releases

### Crear primera versión:

```bash
# Crear tag v1.0.0
git tag -a v1.0.0 -m "🎉 First stable release

Features:
- Smart silence detection with configurable parameters
- iPhone video support (.mov)
- Cross-platform (Linux, macOS)
- Detailed metadata export
- Full documentation"

# Subir tag
git push origin v1.0.0
```

### Crear Release en GitHub:

1. Ve a tu repo → **Releases** → **Create a new release**
2. **Tag:** `v1.0.0`
3. **Title:** `🎉 Auto Jumpcut v1.0.0 - First Release`
4. **Description:**

```markdown
## 🎬 Auto Jumpcut v1.0.0

First stable release of Auto Jumpcut - Automatic video silence remover.

### ✨ Features

- 🎯 Smart silence detection with configurable threshold
- 📱 iPhone video support (.mov, .mp4, .mkv, .avi)
- ⚙️ Adjustable retention parameter for natural flow
- 🎨 Preserves original video quality
- 📊 Detailed metadata exports (JSON + TXT)
- 🚀 Cross-platform (Linux, macOS)

### 📦 Installation

```bash
git clone https://github.com/YOUR-USERNAME/auto-jumpcut.git
cd auto-jumpcut
chmod +x install.sh
./install.sh
```

### 🚀 Quick Start

```bash
source venv/bin/activate
python main.py input/your_video.mov
```

### 📚 Documentation

- [README (Spanish)](README.md)
- [README (English)](README_EN.md)
- [Quick Start Guide](INICIO_RAPIDO.md)

### 🙏 Acknowledgments

Built with Python, FFmpeg, MoviePy, and Pydub.

**Enjoy creating more dynamic videos!** 🎥✨
```

## 📝 Topics/Tags para GitHub

Agrega estos topics en la configuración del repositorio:

```
video-editing
ffmpeg
python
moviepy
video-processing
silence-detection
jumpcut
automation
video-compression
content-creation
iphone-video
pydub
video-trimming
audio-analysis
```

## 🎨 Descripción del Repositorio

```
🎬 Automatic video silence remover - Cut dead air from videos automatically using audio analysis. Perfect for tutorials, presentations, and iPhone videos.
```

## 📄 About Section

- **Website:** (opcional, si tienes)
- **Topics:** (agregar los tags de arriba)
- **License:** MIT

## 🌟 README Badges Adicionales (opcional)

Puedes agregar más badges al README:

```markdown
[![Made with Python](https://img.shields.io/badge/Made%20with-Python-1f425f.svg)](https://www.python.org/)
[![GitHub stars](https://img.shields.io/github/stars/YOUR-USERNAME/auto-jumpcut.svg?style=social&label=Star)](https://github.com/YOUR-USERNAME/auto-jumpcut)
[![GitHub forks](https://img.shields.io/github/forks/YOUR-USERNAME/auto-jumpcut.svg?style=social&label=Fork)](https://github.com/YOUR-USERNAME/auto-jumpcut)
```

## 🔄 Workflow de Desarrollo

### Para futuros cambios:

```bash
# 1. Hacer cambios en el código

# 2. Ver qué cambió
git status
git diff

# 3. Agregar cambios
git add archivo1.py archivo2.py
# o agregar todo:
git add .

# 4. Commit con mensaje descriptivo
git commit -m "✨ Add feature X

- Detailed description
- What changed
- Why it changed"

# 5. Subir a GitHub
git push
```

### Tipos de commits (convención):

- `🎉` `:tada:` - Initial commit
- `✨` `:sparkles:` - New feature
- `🐛` `:bug:` - Bug fix
- `📝` `:memo:` - Documentation
- `🎨` `:art:` - Improve structure/format
- `⚡` `:zap:` - Performance improvement
- `♻️` `:recycle:` - Refactor code
- `🔧` `:wrench:` - Configuration files
- `🚀` `:rocket:` - Deploy/Release

## 🎯 Checklist Final

Antes de hacer el primer push:

- [ ] Todos los archivos `.py` funcionan correctamente
- [ ] README.md está actualizado con info del proyecto
- [ ] README_EN.md tiene la versión en inglés
- [ ] LICENSE está incluido (MIT)
- [ ] .gitignore está configurado (no subir videos/venv)
- [ ] requirements.txt tiene todas las dependencias
- [ ] install.sh funciona correctamente
- [ ] Documentación está completa

## 🎊 ¡Listo!

Una vez subido, comparte tu repo:

```
https://github.com/YOUR-USERNAME/auto-jumpcut
```

Y no olvides:
1. ⭐ Agregar topics al repo
2. 📝 Completar la descripción
3. 🎉 Crear el primer release
4. 📢 Compartir con la comunidad

---

**¡Tu proyecto está listo para el mundo!** 🚀
