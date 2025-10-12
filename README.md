# twigger

A simple yet powerful CLI utility that displays directory and file structure in a tree-like format — similar to the Linux `tree` command, but written in pure Python.

---

## 🚀 Features

- 🗂️ Display folder and file structure recursively  
- 📁 Option to show only directories (`--dirs-only`)  
- 🔢 Limit recursion depth (`--max-depth`)  
- 🚫 Ignore specific files or folders by pattern (`--ignore`)  
- ⚙️ Works on Windows, macOS, and Linux  
- 🐍 100% Python — no external dependencies  

---

## 📦 Installation

Clone the repository and install it locally:

```bash
pip install .
```
Or install in editable (dev) mode:
```bash
pip install -e .
```

## 🧰 Usage
```bash
twigger [path] [options]
```

### Options
| Option | Description | Example |  
|--------|-------------|---------|
| `--dirs-only` | Show only directories | `twigger --dirs-only` |  
| `--max-depth N` | Limit tree depth |	`deptree --max-depth 2` |  
| `--ignore PATTERN ...` | Ignore files/folders matching patterns |	`deptree --ignore .git __pycache__ *.pyc` |

### Examples
```bash
# Display current directory
twigger .

# Show only directories
twigger --dirs-only

# Limit recursion to 2 levels
twigger --max-depth 2

# Ignore .git and __pycache__
twigger --ignore .git __pycache__
```
