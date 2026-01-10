# kCheatSheet - 3D Printing Reference Site

> My primary use for this repo is to make some guides for my Dad. The content is geared towards his needs and environment. This was also an experiment of how quick I could throw the framework together using Copilot and `speckit` (about 90 minutes start to initial publish).

> While this project doesn't use any "real" code (it does have some test code), it leverages Python to pull in `MkDocs` and `MkDocs-Material`. A friend asked me to convert the project to use `uv` to make it better align with workflows that we both share.

Quick reference guides for 3D printing tools and workflows. Built with [MkDocs](https://www.mkdocs.org/) and [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## Features

- 🔍 **Browse Catalog**: Home page listing all available cheat sheets with descriptions
- 📄 **View Content**: Rendered markdown with tables, admonitions, code blocks, and images
- 🧭 **Navigation**: Persistent sidebar and tabs for easy cross-navigation
- 📱 **Mobile-Friendly**: Responsive design works on phones, tablets, and desktops
- 🔎 **Search**: Built-in search to quickly find content
- 🎨 **Professional Theme**: Material Design with dark/light mode support

## Available Cheat Sheets

### Fusion 360
- **[Keyboard Shortcuts](docs/fusion360/keyboard-shortcuts.md)** - Essential keyboard shortcuts for Fusion 360 to speed up your 3D modeling workflow
- **[Export to Bambu Studio](docs/fusion360/export-to-bambu.md)** - Basic step-by-step workflow for exporting models from Fusion 360 to Bambu Studio for 3D printing
- **[Export to Bambu Studio (Advanced)](docs/fusion360/export-to-bambu-advanced.md)** - Detailed workflow with advanced options and troubleshooting
- **[Save As Mesh Dialog Settings](docs/fusion360/save-as-mesh-dialog-settings.md)** - Reference guide for optimal mesh export settings

## Quick Start

### Prerequisites
- Python 3.11 or higher
- [uv](https://github.com/astral-sh/uv) (fast Python package installer)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/kenhia/kCheatSheet.git
   cd kCheatSheet
   ```

2. **Install uv** (if not already installed):
   ```bash
   # Windows (PowerShell)
   irm https://astral.sh/uv/install.ps1 | iex

   # Mac/Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

3. **Install dependencies:**
   ```bash
   uv sync
   ```

4. **Run development server:**
   ```bash
   uv run mkdocs serve
   ```

5. **View site:** Open [http://localhost:8000](http://localhost:8000) in your browser

### Adding New Cheat Sheets

1. **Create markdown file** in appropriate category directory:
   ```bash
   docs/
   └── fusion360/
       └── my-new-cheatsheet.md
   ```

2. **Add frontmatter** to your markdown file:
   ```yaml
   ---
   title: My New Cheat Sheet
   description: Brief description shown in catalog
   ---
   ```

3. **Write content** using markdown with:
   - Tables for shortcuts or settings
   - Admonitions for tips/warnings (`!!! tip "Title"`)
   - Code blocks for commands
   - Images (store in `docs/images/`)

4. **Update navigation** in `mkdocs.yml`:
   ```yaml
   nav:
     - Home: index.md
     - Fusion 360:
         - Keyboard Shortcuts: fusion360/keyboard-shortcuts.md
         - Your New Sheet: fusion360/my-new-cheatsheet.md
   ```

5. **Test locally:**
   ```bash
   mkdocs serve
   ```

## Development

### Running Tests

```bash
# Run all tests
uv run pytest tests/ -v

# Run with coverage
uv run pytest tests/ -v --cov

# Run specific test file
uv run pytest tests/test_site_structure.py -v
```

### Code Quality

```bash
# Format code
uv run ruff format .

# Lint code
uv run ruff check .

# Type checking
uv run mypy tests/
```

### Building for Production

```bash
# Build static site (output in site/ directory)
uv run mkdocs build --strict

# Preview built site
uv run python -m http.server -d site 8000
```

## Project Structure

```
kCheatSheet/
├── .github/
│   └── workflows/
│       └── deploy.yml          # GitHub Actions CI/CD
├── docs/                       # Content directory
│   ├── index.md                # Home page
│   ├── fusion360/              # Fusion 360 cheat sheets
│   │   ├── keyboard-shortcuts.md
│   │   └── export-to-bambu.md
│   └── images/                 # Static images
│       └── fusion360/
├── tests/                      # Test suite
│   ├── conftest.py             # Pytest configuration
│   ├── test_site_structure.py  # Contract tests
│   └── test_build.py           # Integration tests
├── mkdocs.yml                  # MkDocs configuration
├── pyproject.toml              # Project config & dependencies
├── uv.lock                     # Locked dependency versions
├── pyproject.toml              # Tool configuration
└── README.md                   # This file
```

## Deployment

### GitHub Pages (Recommended)

1. **Enable GitHub Pages** in repository settings:
   - Go to Settings > Pages
   - Source: GitHub Actions

2. **Push to main branch:**
   ```bash
   git push origin main
   ```

3. **GitHub Actions will automatically:**
   - Install dependencies
   - Build the site
   - Deploy to GitHub Pages

4. **Access your site** at: `https://kenhia.github.io/kCheatSheet/`

### Manual Deployment

Build and deploy to any static hosting:

```bash
# Build site
mkdocs build --strict

# Upload site/ directory to your host
# - Netlify: Drag site/ to Netlify dashboard
# - Vercel: Connect repository and select site/ as output
# - AWS S3: aws s3 sync site/ s3://your-bucket/
```

## Contributing

### Adding Content

1. Fork the repository
2. Create a feature branch: `git checkout -b add-bambu-cheatsheet`
3. Add your cheat sheet markdown file
4. Update `mkdocs.yml` navigation
5. Test locally: `mkdocs serve`
6. Submit pull request

### Content Guidelines

- **Concise**: Focus on most-used features and shortcuts
- **Visual**: Use tables for organized information
- **Helpful**: Add tips, warnings, and notes with admonitions
- **Accessible**: Include descriptive alt text for all images
- **Tested**: Verify all information is accurate

### Code Contributions

1. Follow [PEP 8](https://pep8.org/) style guide
2. Add tests for new functionality
3. Ensure all tests pass: `uv run pytest tests/`
4. Format code: `ruff format .`
5. Pass linting: `ruff check .`

## Technology Stack

- **[MkDocs](https://www.mkdocs.org/)** - Static site generator
- **[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)** - Theme
- **[Python-Markdown](https://python-markdown.github.io/)** - Markdown extensions
- **[pytest](https://pytest.org/)** - Testing framework
- **[ruff](https://docs.astral.sh/ruff/)** - Linting and formatting
- **[GitHub Actions](https://github.com/features/actions)** - CI/CD pipeline

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- Material for MkDocs theme by [squidfunk](https://github.com/squidfunk)
- MkDocs by [Tom Christie](https://github.com/tomchristie)

## Support

- **Issues**: [GitHub Issues](https://github.com/kenhia/kCheatSheet/issues)
- **Discussions**: [GitHub Discussions](https://github.com/kenhia/kCheatSheet/discussions)

---

*Built with ❤️ for the 3D printing community*
