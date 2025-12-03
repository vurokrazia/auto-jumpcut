# 🎬 Auto Jumpcut

Automatic video silence remover. Detects and eliminates pauses without content to create more dynamic and fluid videos.

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-required-green.svg)](https://ffmpeg.org/)

> **Perfect for:** Tutorials, presentations, podcasts, screencasts, and iPhone videos

[🇪🇸 Versión en Español](README.md)

## ✨ Features

- 🎯 **Smart silence detection** with configurable threshold
- 📱 **iPhone video support** (.mov, .mp4, .mkv, .avi)
- ⚙️ **Adjustable "retention" parameter** for natural flow
- 🎨 **Preserves original quality** (resolution, codec, bitrate)
- 📊 **Detailed metadata** exports (JSON + TXT logs)
- 🖥️ **Command-line interface** with customizable parameters
- 🚀 **Cross-platform** (Linux, macOS)

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- FFmpeg

### Installation

**Linux (Ubuntu/Debian):**
```bash
sudo apt update && sudo apt install ffmpeg python3 python3-pip python3-venv
```

**macOS:**
```bash
brew install ffmpeg python3
```

**Install Auto Jumpcut:**
```bash
# Clone repository
git clone https://github.com/YOUR-USERNAME/auto-jumpcut.git
cd auto-jumpcut

# Run installer
chmod +x install.sh
./install.sh
```

### Basic Usage

```bash
# Activate environment
source venv/bin/activate

# Process a video
python main.py input/your_video.mov

# With custom parameters
python main.py input/video.mov -t -45 -m 1000 -r 15
```

## 📖 How It Works

1. **Extract audio** from video
2. **Analyze audio** to detect silence segments using volume threshold
3. **Build segment list** applying retention percentage
4. **Cut video** keeping only segments with content
5. **Export** final video + metadata logs

### Silence Detection

The system considers as "silence":
- **Absolute silence:** Amplitude ≈ 0
- **Background noise:** Constant low level without variations

**Key Parameters:**
- **Threshold (-40 dBFS):** Everything below is considered silence
- **Min duration (500ms):** Shorter pauses are not cut
- **Retention (10%):** Keeps small portion of each silence for naturalness

## ⚙️ Parameters

| Parameter | Description | Default | Example |
|-----------|-------------|---------|---------|
| `video` | Video path (required) | - | `input/video.mov` |
| `-t, --threshold` | Silence threshold (dBFS) | -40 | `-t -45` |
| `-m, --min-silence` | Min silence duration (ms) | 500 | `-m 1000` |
| `-r, --retention` | % silence to keep | 10 | `-r 15` |
| `-o, --output` | Output path | auto | `-o output/video.mp4` |

## 🎯 Usage Examples

```bash
# Standard cut
python main.py input/video.mov

# More sensitive (less cutting)
python main.py input/video.mov -t -50

# More aggressive (more cutting)
python main.py input/video.mov -t -35

# Only cut long silences (>1 second)
python main.py input/video.mov -m 1000

# Keep 20% of each silence (more natural)
python main.py input/video.mov -r 20

# iPhone video optimized
python main.py input/iphone_video.mov -t -40 -r 12
```

## 📊 Output

For each processed video you get:

1. **Clean video** → `output/video_clean.mov`
2. **JSON metadata** → `logs/video_clean_metadata.json`
3. **Text log** → `logs/video_clean_log.txt`

### Example Output:

```
⏱️  Original duration:     00:05:30
⏱️  Final duration:        00:03:45
🗑️  Time removed:          00:01:45
📉 Reduction:             31.8%
```

## 🎨 Recommended Settings by Video Type

| Video Type | Threshold | Min Silence | Retention |
|-----------|-----------|-------------|-----------|
| Clean presentation | -40 dBFS | 500ms | 10% |
| Casual conversation | -45 dBFS | 800ms | 15% |
| Video with background noise | -35 dBFS | 500ms | 10% |
| Podcast/interview | -40 dBFS | 1000ms | 20% |
| Tutorial/class | -42 dBFS | 600ms | 12% |

## 🔧 Advanced Configuration

Edit [config.py](config.py) to change default values:

```python
# Silence detection
SILENCE_THRESH = -40        # Threshold in dBFS
MIN_SILENCE_LEN = 500       # Minimum in ms
SILENCE_RETENTION = 10      # % to keep

# Output quality
OUTPUT_FORMAT = 'same'      # 'same', 'mp4', 'mov', 'mkv'
OUTPUT_QUALITY = 'same'     # 'same', 'high', 'medium', 'low'
```

## 🔄 Batch Processing

Process multiple videos:

```bash
#!/bin/bash
source venv/bin/activate

for video in input/*.{mov,mp4,mkv}; do
    if [ -f "$video" ]; then
        echo "Processing: $video"
        python main.py "$video" -t -40 -r 12
    fi
done
```

## 🛠️ Troubleshooting

### Video too choppy
```bash
# Increase silence retention
python main.py input/video.mov -r 20
```

### Voice parts were cut
```bash
# Lower threshold (less strict)
python main.py input/video.mov -t -50
```

### Too many silences remain
```bash
# Higher threshold (more aggressive)
python main.py input/video.mov -t -35
```

## 📂 Project Structure

```
auto-jumpcut/
├── main.py                  # Main script
├── extract_audio.py         # Phase 1: Audio extraction
├── detect_silence.py        # Phase 2: Silence detection
├── cut_video.py             # Phase 4: Video cutting
├── export_metadata.py       # Phase 5: Metadata export
├── config.py                # Configuration
│
├── requirements.txt         # Python dependencies
├── install.sh               # Installation script
├── LICENSE                  # MIT License
│
├── README.md                # Spanish docs
├── README_EN.md             # English docs (this file)
│
├── input/                   # Input videos
├── output/                  # Processed videos
├── temp/                    # Temporary files
└── logs/                    # Metadata and logs
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- 🐛 Report bugs
- 💡 Suggest features
- 🔧 Submit pull requests

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🌟 Acknowledgments

- Built with [FFmpeg](https://ffmpeg.org/)
- Uses [MoviePy](https://zulko.github.io/moviepy/) for video processing
- Audio detection with [Pydub](https://github.com/jiaaro/pydub)

## 📚 Documentation

- [Quick Start Guide](INICIO_RAPIDO.md) (Spanish)
- [Technical Plan](PLAN_PROYECTO.md) (Spanish)
- [Configuration](config.py)

---

**Make your videos more dynamic by automatically removing silences!** 🚀

*If you find this project useful, consider giving it a ⭐ on GitHub!*
