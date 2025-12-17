# Hospital Management (In-Memory)

Simple in-memory hospital appointment management CLI.

## Features
- Add, view, update and delete appointments (in-memory only).

## Usage
Install from source and run:

```bash
python -m pip install --upgrade build
python -m build
python -m hospital_mmanagement
# or, after installing the package
hospital-management
```

## Packaging
This project uses `pyproject.toml` + `setuptools` to build sdist and wheels.

## Notes
- Data is kept in memory and is not persisted.

## License
MIT
