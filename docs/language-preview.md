# KTax PULSE — Browser Python

KTax's PULSE workspace runs **real Python** in the browser using [Pyodide](https://pyodide.org/), a WebAssembly distribution of CPython. The editor accepts normal Python source code and local `.py` files.

## Run a Python program

```python
name = "KTax"
for step in range(1, 4):
    print(f"{name} signal {step}")
```

Press **Run Python** to execute the current editor contents. Output and errors appear in the console. The first page load downloads the Python runtime from the Pyodide CDN, so an internet connection is required.

## Open and save scripts

- **Open .py** loads a Python file from the user's device into the editor.
- **Save .py** downloads the current editor contents as `main.py`.
- The editor runs the current contents as a single Python script.

## Graphics helper

KTax provides an optional module named `pulse` for drawing on the Creation Stage. It is a KTax helper, not a replacement for Python's syntax or standard library.

```python
import pulse

pulse.clear("#101827")
pulse.rect(60, 60, 180, 110, "#65d9e8")
pulse.circle(360, 130, 55, "#a78bfa")
pulse.text(60, 230, "Hello from Python!", "#ffffff", 22)
```

Functions:

- `pulse.clear(color)` — clear the canvas with a background color.
- `pulse.rect(x, y, width, height, color)` — draw a filled rectangle.
- `pulse.circle(x, y, radius, color)` — draw a filled circle.
- `pulse.text(x, y, value, color, size)` — draw text.

## Python compatibility

The runtime is CPython through Pyodide/WebAssembly, not a server-side Python process or desktop Python installation. Standard Python language features and Pyodide-compatible packages are supported. Packages requiring native extensions or unrestricted operating-system access may not work. Packages can be installed from within a script using `micropip` when compatible.

The browser sandbox also limits filesystem, process, and network access compared with desktop Python. The current file workflow opens one `.py` file at a time; multi-file project support is a future improvement.

## Runtime details

- Pyodide version: 314.0.8
- Runtime: browser WebAssembly
- Source: `https://cdn.jsdelivr.net/pyodide/v314.0.8/full/`
- No local Python installation or server-side execution is required.
