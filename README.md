# KTax Academy

KTax is a browser-based Python learning and execution platform. Its PULSE workspace uses **Pyodide**, which runs CPython compiled to WebAssembly, so Python code executes in the browser without a local Python installation.

## Run locally

Open `index.html` in a modern browser with an internet connection. The page downloads the Python runtime from the Pyodide CDN when it starts. No local build step is required.

## What works in the current preview

- Run ordinary Python scripts in the browser
- Open local `.py` files and save editor contents as `.py`
- Python output and error tracebacks in the console
- Python `input()` through a browser prompt
- Python functions, classes, loops, exceptions, comprehensions, and standard language features
- Pyodide-compatible Python standard-library modules
- Optional `pulse` graphics helper for drawing on the KTax canvas
- Beginner Python lessons with runnable examples

Example graphics:

```python
import pulse

pulse.clear("#101827")
pulse.rect(60, 60, 180, 110, "#65d9e8")
pulse.circle(360, 130, 55, "#a78bfa")
pulse.text(60, 230, "Hello from Python!", "#ffffff", 22)
```

## Compatibility notes

This is browser Python powered by Pyodide, not a full desktop Python installation. Pure-Python scripts and packages supported by Pyodide are the best fit. Packages that require native operating-system extensions, desktop windows, unrestricted filesystem access, or direct hardware access may not work. Additional packages can be installed in Python using Pyodide's `micropip` where supported.

The browser must be able to download the runtime from the CDN. The first startup can take a little time.

## Deploy

KTax is a static website and can be deployed through Cloudflare Pages with the repository root as the output directory. No framework or build command is needed.

## Project structure

- `index.html` — Academy interface, Python editor, Pyodide loader, and browser graphics bridge
- `examples/` — example Python scripts and older PULSE language prototypes
- `docs/` — current Python runtime notes and compatibility information

## Next steps

1. Test Python runtime startup and common scripts across browsers.
2. Improve file handling so projects can include multiple Python files.
3. Add package management and examples for supported libraries.
4. Expand the graphics helper into a richer 2D creation API.
5. Add optional interactive input, audio, and game-development tools.
