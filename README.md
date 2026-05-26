# Cyberpunk Terminal Internet Speed Meter

## Product Goal
Build a futuristic cyberpunk-styled, terminal-based Internet speed meter with real-time download/upload monitoring and an optional desktop GUI widget, distributed via a public GitHub repository with complete installation and usage documentation.

## Core MVP Features
- Real-time download and upload speed measurement
- Live terminal UI with animated cyberpunk-style meters
- Fully responsive layout across all terminal sizes
- Keyboard-driven interactive controls
- Low-latency continuous monitoring mode
- One-click speed test mode (ping, download, upload)
- Optional lightweight desktop GUI widget mirroring live speeds
- Cross-platform support (Linux, macOS, Windows)

## MVP UX / UI Scope
- Neon cyberpunk color palette optimized for dark terminals
- Clear visual separation of download vs upload metrics
- Minimalist HUD-style layout with smooth refresh
- Accessibility-safe contrast with configurable themes
- Zero mouse dependency in terminal mode

## Technical MVP Scope
- Terminal-first architecture with optional GUI extension
- Single binary / command entry point
- Local-only processing (no paid or private services)
- Offline-safe startup with graceful failure states
- Minimal dependencies for fast install

## Distribution & Delivery
- Public GitHub repository
- Clear README with install, run, update, and uninstall steps
- Cross-platform installation instructions
- CLI usage reference and keyboard shortcuts
- Screenshot and GIF previews (terminal + widget)

## Non-Goals (Out of MVP)
- User accounts or cloud dashboards
- Historical analytics or long-term logging
- Mobile support
- Paid APIs or proprietary services

## Dependencies Needed
- **speedtest-cli**: Measures download, upload, and ping using public speed test servers.
- **rich**: Creates colorful terminal output, tables, panels, and live updates.
- **textual**: Builds a responsive and interactive terminal UI.
- **psutil**: Reads system and network statistics for live monitoring.
- **requests**: Handles network requests and fallback connectivity checks.
- **asyncio**: Supports non-blocking real-time updates and live refresh loops.
- **platformdirs**: Stores config, cache, and logs in OS-appropriate locations.
- **pyinstaller**: Packages the app into a distributable desktop executable.
- **tkinter** or **PySide6**: Powers the lightweight desktop GUI widget.
- **setuptools**: Supports packaging and installation through Python tooling.
- **wheel**: Builds installable distribution packages.

## Frameworks Needed
- **Textual**: For the terminal UI and interaction layer.
- **Rich**: For polished terminal rendering and live status output.
- **Tkinter** or **PySide6**: For the optional desktop widget UI.
- **Asyncio-based event handling**: For smooth real-time refresh behavior.

## Programming Languages Needed
- **Python**: Main language for the terminal tool, logic, and widget.
- **Shell scripting (Bash / Zsh / PowerShell)**: For setup, launch, and install helpers.

## Command-line Tools Needed
- **Git**: Version control and GitHub repository management.
- **GitHub CLI**: Creates and manages the public repository from the terminal.
- **pip**: Installs Python dependencies.
- **virtualenv** or **venv**: Creates isolated Python environments.
- **pytest**: Runs automated tests.
- **ruff**: Linting and code quality checks.
- **black**: Code formatting.
- **pyinstaller**: Builds standalone executables.
- **curl**: Checks connectivity and supports quick network diagnostics.
- **make**: Automates install, test, build, and release commands.

## Totally Free Integrations
- **GitHub Public Repositories**: Free source hosting and sharing.
- **GitHub Actions**: Free CI for testing, linting, and build automation.
- **Speedtest.net public servers**: Free speed test endpoints.
- **Fast.com**: Free download-speed fallback source.
- **Ookla Speedtest public network**: Free test infrastructure where supported.
- **PyPI**: Free Python package distribution.
- **Open-source terminal libraries**: Free UI and rendering support.
- **Local system networking APIs**: Free, no paid external services required.

## UI UX Design Principles and Guidelines
- **Cyberpunk visual identity**: Neon highlights, dark background, futuristic HUD styling.
- **High contrast readability**: Clear text visibility in dark terminal environments.
- **Responsive layout**: Auto-adjust to different terminal sizes and aspect ratios.
- **Real-time feedback**: Immediate visual updates for speed, ping, and connection state.
- **Clear metric separation**: Distinct display sections for download, upload, and latency.
- **Minimal cognitive load**: Simple labels, concise status indicators, and uncluttered panels.
- **Keyboard-first interaction**: Fully usable without mouse input.
- **Accessibility-safe color use**: Do not rely on color alone to convey meaning.
- **Graceful error states**: Clear messages for offline, slow, or blocked network conditions.
- **Consistent motion language**: Smooth refreshes and subtle animation for live data.
- **Cross-terminal consistency**: Reliable appearance across Linux, macOS, and Windows terminals.
- **Widget compactness**: Desktop widget should be small, glanceable, and always readable.
- **Installation clarity**: Clear steps for setup, run, update, and uninstall in the repository README.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/YOUR_USERNAME/cyberpunk-speed-meter.git
    cd cyberpunk-speed-meter
    ```
2.  **Create a virtual environment (recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Terminal UI
To run the terminal-based speed meter:
```bash
python3 app.py
```

**Controls:**
- `q`: Quit the application
- `t`: Run a one-time speed test (download, upload, ping)

### Desktop Widget
To run the lightweight desktop GUI widget:
```bash
python3 widget.py
```

### Building Executables
To build standalone executables for the terminal app and the widget:
```bash
make build
```
Executables will be found in the `dist/` directory.

## Screenshots/GIFs
*(Coming Soon!)*

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing
Contributions are welcome! Please see the [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Troubleshooting
*(Coming Soon!)*

## Release Notes
See the [RELEASE_NOTES.md](RELEASE_NOTES.md) file for details on releases and changes.
