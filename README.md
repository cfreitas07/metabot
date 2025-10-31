# MetaBOT

A PyQt6 application with a well-organized structure for easy feature expansion.

## Project Structure

```
MetaBOT/
├── main.py                 # Application entry point
├── app/                    # Main application code
│   ├── __init__.py
│   ├── main_window.py     # Main window implementation
│   ├── widgets/           # Custom widgets
│   │   └── __init__.py
│   ├── utils/             # Utility functions
│   │   └── __init__.py
│   └── config/            # Configuration settings
│       └── __init__.py
├── resources/             # Static resources
│   ├── icons/            # Icon files
│   └── images/           # Image files
├── tests/                # Test files
│   └── __init__.py
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Installation

1. Install dependencies:
```bash
python3 -m pip install -r requirements.txt
```

## Running the Application

```bash
python3 main.py
```

## Adding New Features

### Adding a Custom Widget

1. Create a new file in `app/widgets/` (e.g., `my_widget.py`)
2. Import and use it in `main_window.py` or other components
3. Add it to `app/widgets/__init__.py` for easy importing

### Adding Utilities

1. Add utility functions to `app/utils/`
2. Import them where needed

### Adding Configuration

1. Add configuration constants to `app/config/__init__.py`

## Development

The project structure is organized to facilitate:
- **Modularity**: Separate components into widgets, utils, and config
- **Scalability**: Easy to add new features without cluttering
- **Maintainability**: Clear separation of concerns

