# CleanForge AI - Modern Desktop System Optimizer

A powerful, modern desktop system optimizer built with Python and PySide6. CleanForge AI provides intelligent system cleaning, optimization, and monitoring capabilities with a sleek dark-themed user interface.

## Features

- 🎨 **Modern UI**: Dark-themed interface built with PySide6
- 💻 **Cross-Platform**: Works on Windows, macOS, and Linux
- ⚡ **System Optimization**: Clean junk files, optimize performance
- 📊 **System Monitoring**: Real-time system metrics and statistics
- 🔍 **Smart Detection**: Intelligent file and process detection
- 💾 **Database Support**: Local database for tracking optimization history
- 🎭 **Theme Engine**: Beautiful dark theme with modern styling

## System Requirements

- **Python**: 3.8 or higher
- **OS**: Windows, macOS, or Linux
- **RAM**: 512MB minimum
- **Disk Space**: 200MB for installation

## Installation

Choose the installation method for your operating system:

### Windows

#### Option 1: Using pip (Recommended)

1. **Install Python** (if not already installed)
   - Download from [python.org](https://www.python.org/downloads/)
   - Make sure to check "Add Python to PATH" during installation

2. **Open Command Prompt** and run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run CleanForge**:
   ```bash
   python main.py
   ```

#### Option 2: Using PowerShell

```powershell
# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

#### Option 3: Create a Virtual Environment (Recommended for Development)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run CleanForge
python main.py
```

### macOS

#### Option 1: Using Homebrew (Recommended)

1. **Install Homebrew** (if not already installed):
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. **Install Python**:
   ```bash
   brew install python@3.11
   ```

3. **Clone and install CleanForge**:
   ```bash
   cd cleanforge
   pip3 install -r requirements.txt
   python3 main.py
   ```

#### Option 2: Using Python.org Installer

1. **Download Python** from [python.org](https://www.python.org/downloads/)
2. **Install and run**:
   ```bash
   pip3 install -r requirements.txt
   python3 main.py
   ```

#### Option 3: Using Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run CleanForge
python3 main.py
```

### Linux

#### Debian/Ubuntu

1. **Install Python and dependencies**:
   ```bash
   sudo apt-get update
   sudo apt-get install python3 python3-pip python3-venv
   ```

2. **Install CleanForge**:
   ```bash
   cd cleanforge
   pip3 install -r requirements.txt
   ```

3. **Run CleanForge**:
   ```bash
   python3 main.py
   ```

#### Fedora/RHEL

1. **Install Python and dependencies**:
   ```bash
   sudo dnf install python3 python3-pip
   ```

2. **Install CleanForge**:
   ```bash
   cd cleanforge
   pip3 install -r requirements.txt
   ```

3. **Run CleanForge**:
   ```bash
   python3 main.py
   ```

#### Arch Linux

1. **Install Python and dependencies**:
   ```bash
   sudo pacman -S python python-pip
   ```

2. **Install CleanForge**:
   ```bash
   cd cleanforge
   pip3 install -r requirements.txt
   ```

3. **Run CleanForge**:
   ```bash
   python3 main.py
   ```

#### Using Virtual Environment (Recommended)

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run CleanForge
python3 main.py
```

## Dependencies

CleanForge AI requires the following Python packages:

- **PySide6** (≥6.6): Qt6 bindings for Python - provides the GUI framework
- **psutil** (≥5.9): Cross-platform system and process utilities
- **send2trash** (≥1.8): Safe file deletion (moves to trash/recycle bin)
- **watchdog** (≥4.0): File system monitoring and event handling

These are automatically installed when you run `pip install -r requirements.txt`

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/R4nkW0rld/cleanforge.git
cd cleanforge
```

### 2. Install Dependencies

```bash
# Windows
pip install -r requirements.txt

# macOS/Linux
pip3 install -r requirements.txt
```

### 3. Run the Application

```bash
# Windows
python main.py

# macOS/Linux
python3 main.py
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'PySide6'"

**Solution**: Ensure dependencies are installed:
```bash
pip install -r requirements.txt
```

### Application won't start on macOS

**Solution**: Check if Python is properly installed and in PATH:
```bash
which python3
python3 --version
```

### Linux: GUI won't display

**Solution**: Ensure you have a display server running:
```bash
# For X11
echo $DISPLAY

# If empty, you need a display server
```

### "Permission denied" on Linux

**Solution**: Make main.py executable:
```bash
chmod +x main.py
```

### Virtual Environment Issues

**Solution**: Recreate the virtual environment:
```bash
# Windows
rmdir /s venv
python -m venv venv
venv\Scripts\activate

# macOS/Linux
rm -rf venv
python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

## Usage

Launch the application using the commands above. The CleanForge AI interface will open with:

- **Dark Theme**: Modern, eye-friendly interface
- **System Stats**: Real-time monitoring of system resources
- **Optimization Tools**: Easy access to cleaning and optimization features
- **History**: Track optimization activities and system improvements

## Development

To contribute to CleanForge AI:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Project Structure

```
cleanforge/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── app/                    # Main application package
│   ├── core/              # Core functionality (config, logging, database)
│   ├── platform/          # Platform detection and OS-specific code
│   ├── ui/                # User interface components
│   └── themes/            # Theme engine and styling
└── README.md              # This file
```

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For issues, questions, or suggestions, please:

1. Check existing issues on [GitHub Issues](https://github.com/R4nkW0rld/cleanforge/issues)
2. Create a new issue with detailed information
3. Include your OS, Python version, and error messages

## Version

Current version: See `app/__version__` or run with `-v` flag:
```bash
python main.py -v
```

---

**CleanForge AI** - Optimize your system with intelligence and elegance. ✨
