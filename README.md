# 🏗️ Steel Backbone of the Planet: Global Crude Steel Production (1950 – Oct 2026) | 3D Bar Chart Race
# 🏗️ Стальной хребет планеты: Выплавка стали по странам (1950 – Окт 2026) | 3D-генератор видео

![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![Format 9:16 MP4](https://img.shields.io/badge/Output-1080x1920%20MP4%20(30%20FPS)-f97316.svg)
![Audio CC0](https://img.shields.io/badge/Audio-CC0%201.0%20Public%20Domain-success.svg)

**[English](#english)** | **[Русский](#русский)**

---

## 🖼️ Visual Preview / Превью кадров (1975 vs 2026)

| **1975: Cold War & Japanese Miracle / Эпоха СССР, США и Японии** | **2026: Modern Industrial Giants / Современная эра Китая и Индии** |
| :---: | :---: |
| ![1975 Preview](previews/preview_1975.png) | ![2026 Preview](previews/preview_2026.png) |

---

<a name="english"></a>
## 🇬🇧 English

### Overview
An automated, self-contained Python pipeline that renders a **40-second vertical HD (9:16, 1080x1920, 30 FPS) MP4 video** with an industrial foundry synth and anvil percussion soundtrack. It visualizes the historical evolution of **Annual Crude Steel Production by Country (in Million Metric Tonnes, Mt)** from **1950 to October 2026** based on World Steel Association (`worldsteel`) historical archives.

### Key Features
* **Molten Forged Steel & Gunmetal Palette:** Deep blast-furnace anthracite background (`#090b10` / `#10141d`) paired with brushed gunmetal-blue steel billets (`#334155` -> `#94a3b8`) that transition into an incandescent **molten orange-amber forge glow** (`#f97316` -> `#fef08a`) at the hot nose.
* **Octagonal Chamfered 3D Steel Billets:** Every bar is shaped as a heavy 3D forged steel billet with a flush axis base, a 45-degree octagonal chamfered nose, twin longitudinal I-beam specular ridges, and an extruded bottom-right slag/gunmetal block base.
* **Thermal Forge & Spark Animations:**
  * **Rising Forge Sparks:** Dual-tone incandescent sparks (`#fef08a` and `#f97316`) rapidly drift upward with thermal turbulence in the background.
  * **Induction Heat Wave & Surge Indicators (`▲` / `▼`):** A thermal induction wave travels along each steel billet, while rapid industrial expansions (`▲`) intensify the molten glow at the billet tip.
* **Royalty-Free Soundtrack (`CC0 1.0`):** Automatically synthesizes a 40-second stereo track (*"Forge of Titans"* — rhythmic blast-furnace synth bass, warm harmonic pad, and resonant metallic anvil strikes) and generates a `MUSIC_LICENSE_CC0.txt` certificate for safe monetization on YouTube Shorts, Instagram Reels, and TikTok.
* **Zero System Clutter (Auto-Venv & Self-Cleanup):** `run.py` automatically creates a temporary `.venv_steel_race` virtual environment, installs all required packages (including a portable `FFmpeg` binary via `imageio-ffmpeg`), renders the final `.mp4`, and completely removes the virtual environment and temporary files upon completion (while keeping `previews/` intact).

### Quick Start
1. Ensure **Python 3.8+** is installed on your machine.
2. Clone this repository or extract the project archive.
3. Run the generator with a single command:
   ```bash
   python run.py
   ```
   *(On macOS/Linux, you may use `python3 run.py`)*.

### Repository Structure & Output Files
* `run.py` — Self-contained 3D video & audio generator script (100% English codebase).
* `previews/preview_1975.png` & `previews/preview_2026.png` — High-resolution 9:16 frame previews for GitHub documentation.
* `global_steel_production_1950_2026_shorts.mp4` — Final 40-second 1080x1920 vertical video with audio (generated upon running `run.py`).
* `MUSIC_LICENSE_CC0.txt` — Public Domain (CC0 1.0) license certificate for the audio track.
* `YOUTUBE_DESCRIPTION.txt` — Ready-to-use title, description, data sources, and tags for social media publishing.

---

<a name="русский"></a>
## 🇷🇺 Русский

### Описание проекта
Полностью автономный генератор на Python, создающий **40-секундный вертикальный видеоролик высокой четкости (9:16, 1080x1920, 30 FPS) в формате `.mp4`** с металлургическим индастриал-саундтреком. Видео наглядно демонстрирует динамику **мировой выплавки стали по странам (в миллионах метрических тонн, Mt)** с **1950 по октябрь 2026 года** на основе официальной статистики Всемирной ассоциации стали (**World Steel Association / worldsteel**).

### Ключевые особенности
* **Палитра «Вороненая сталь и расплавленный металл»:** Глубокий антрацитовый фон литейного цеха (`#090b10` / `#10141d`) в сочетании с 3D-заготовками из холодной шлифованной стали (`#334155` -> `#94a3b8`), раскаляющимися на правом торце до ярко-оранжевого и бело-желтого свечения расплавленного металла (`#f97316` -> `#fef08a`).
* **Граненая 3D-геометрия стального проката (слитки со скошенной фаской):** Каждая полоска выполнена в виде массивной стальной заготовки (блюма/сляба) с плоским основанием у оси, 45-градусным восьмиугольным скосом на вершине, двойным продольным ребром жесткости и выступающей 3D-подложкой.
* **Термическая анимация и искры окалины:**
  * **Летящие искры горна:** На заднем плане с термической турбулентностью поднимаются двухцветные раскаленные искры (`#fef08a` и `#f97316`).
  * **Индукционная тепловая волна и индикаторы (`▲` / `▼`):** Вдоль каждого стального слитка пробегает волна индукционного нагрева, а периоды бурного индустриального роста (`▲`) усиливают накал вершины слитка.
* **Лицензионно чистая музыка (`CC0 1.0`):** Скрипт процедурно синтезирует 40-секундную стереодорожку (*«Forge of Titans»* — ритмичный индустриальный бас доменной печи, гармонический пэд и резонирующие удары молота по наковальне) и создает сертификат `MUSIC_LICENSE_CC0.txt`.
* **Полная самоочистка (Auto-Venv & Cleanup):** При запуске `run.py` сам создает изолированную виртуальную среду `.venv_steel_race`, скачивает внутрь все библиотеки и портативный видеокодек `FFmpeg` (`imageio-ffmpeg`), собирает готовый `.mp4` и автоматически удаляет виртуальную среду и временные файлы после завершения (сохраняя папку `previews/` для GitHub).

### Быстрый запуск
1. Убедитесь, что у вас установлен **Python 3.8+**.
2. Склонируйте репозиторий или распакуйте архив проекта.
3. Запустите генерацию одной командой в терминале (PowerShell / Bash):
   ```bash
   python run.py
   ```
   *(На macOS / Linux может использоваться команда `python3 run.py`)*.

### Структура репозитория и итоговые файлы
* `run.py` — автономный скрипт генерации 3D-видео и аудио (весь код на английском языке).
* `previews/preview_1975.png` и `previews/preview_2026.png` — превью кадров высокого разрешения для витрины GitHub.
* `global_steel_production_1950_2026_shorts.mp4` — готовый 40-секундный вертикальный видеоролик со звуком (создается после запуска `run.py`).
* `MUSIC_LICENSE_CC0.txt` — сертификат свободной лицензии (CC0 1.0 Public Domain) на музыкальную дорожку.
* `YOUTUBE_DESCRIPTION.txt` — готовые заголовки, описание, источники и теги для загрузки на YouTube / Reels / TikTok.
