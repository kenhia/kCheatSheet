# Quickstart Guide: 3D Printing Cheat Sheet Website

**Feature**: 001-cheatsheet-site  
**Purpose**: Get the MkDocs cheat sheet site up and running quickly  
**Audience**: Developers implementing this feature  
**Date**: 2026-01-07

## Prerequisites

- **Python 3.8+** (Python 3.11 recommended)
- **Git** installed
- **Text editor** or IDE (VS Code recommended)
- **Terminal/Command Prompt** access

## Quick Start (5 Minutes)

### 1. Install MkDocs and Dependencies

```bash
# Install required packages
pip install mkdocs mkdocs-material

# Verify installation
mkdocs --version
# Should show: mkdocs, version 1.5.x or higher
```

### 2. Create Basic Project Structure

```bash
# Navigate to repository root
cd kCheatSheet

# Create docs directory
mkdir docs

# Create home page
echo "# Welcome to kCheatSheet" > docs/index.md

# Create mkdocs.yml configuration
cat > mkdocs.yml << 'EOF'
site_name: kCheatSheet - 3D Printing References
site_description: Quick reference guides for Fusion 360, Bambu Studio, and 3D printing tools

theme:
  name: material
  palette:
    primary: indigo
    accent: blue
  features:
    - navigation.instant
    - navigation.tabs
    - search.highlight

plugins:
  - search

markdown_extensions:
  - tables
  - admonition
  - pymdownx.details
  - pymdownx.superfences
  - pymdownx.tabbed:
      alternate_style: true
  - attr_list
  - md_in_html
EOF
```

### 3. Start Development Server

```bash
# Start local server with auto-reload
mkdocs serve

# Open browser to: http://localhost:8000
```

You should see your site running! Any changes to markdown files will auto-reload.

---

## Adding Content (10 Minutes)

### Create Your First Cheat Sheet

```bash
# Create Fusion 360 category
mkdir docs/fusion360

# Create keyboard shortcuts cheat sheet
cat > docs/fusion360/keyboard-shortcuts.md << 'EOF'
---
title: Fusion 360 Keyboard Shortcuts
description: Essential keyboard shortcuts for Fusion 360 to speed up your 3D modeling workflow
---

# Fusion 360 Keyboard Shortcuts

Quick reference for the most commonly used shortcuts in Autodesk Fusion 360.

## Navigation

| Shortcut | Action | Notes |
|----------|--------|-------|
| **Shift + MMB** | Pan view | Hold shift and middle mouse button |
| **MMB** | Rotate view | Middle mouse button drag |
| **Scroll Wheel** | Zoom in/out | |
| **F** | Fit to view | Centers selected objects |
| **Home** | Reset view | Returns to default orientation |

## Modeling

| Shortcut | Action | Windows | Mac |
|----------|--------|---------|-----|
| **Box** | Create box | `B` | `B` |
| **Circle** | Create circle | `C` | `C` |
| **Extrude** | Extrude feature | `E` | `E` |
| **Revolve** | Revolve feature | `R` | `R` |
| **Fillet** | Add fillet | `F` | `F` |

## Tips

!!! tip "Pro Tip"
    Press `S` to open the search dialog and type any command name for quick access!

!!! warning "Mac Users"
    Replace `Ctrl` with `Cmd` for most shortcuts on macOS.
EOF
```

### Update Navigation

Edit `mkdocs.yml` to add the new page to navigation:

```yaml
# Add at the end of mkdocs.yml
nav:
  - Home: index.md
  - Fusion 360:
      - Keyboard Shortcuts: fusion360/keyboard-shortcuts.md
```

### Add Images (Optional)

```bash
# Create images directory
mkdir -p docs/images/fusion360

# Copy your screenshots to docs/images/fusion360/
# Reference in markdown:
```markdown
![Export dialog](../images/fusion360/export-dialog.png)
```

---

## Creating the Second Cheat Sheet

```bash
# Create F360 to Bambu workflow cheat sheet
cat > docs/fusion360/export-to-bambu.md << 'EOF'
---
title: Export Model from F360 and Load in Bambu Studio
description: Step-by-step workflow for exporting STL files from Fusion 360 and importing them into Bambu Studio for 3D printing
---

# Export Model from F360 and Load in Bambu Studio

Complete workflow for taking your Fusion 360 designs to 3D printing with Bambu Studio.

## Prerequisites

- Fusion 360 installed and model ready to export
- Bambu Studio installed (latest version)
- Bambu Lab printer connected or configured

## Step 1: Prepare Model in Fusion 360

### 1.1 Check Model Integrity

!!! warning "Before Export"
    Ensure your model is manifold (watertight) for successful 3D printing!

1. Select the component or body to export
2. Go to **Inspect** → **Interference**
3. Verify no errors are reported

### 1.2 Position Model

- Orient model for optimal printing (flat base on bottom)
- Consider support requirements

## Step 2: Export as STL

### 2.1 Access Export Dialog

1. Right-click the component in the Browser
2. Select **Save As STL** or **Save As Mesh**
3. Export dialog appears

### 2.2 Configure Export Settings

| Setting | Recommended Value | Notes |
|---------|------------------|-------|
| **Format** | Binary | Smaller file size |
| **Refinement** | High | Better quality, larger file |
| **Surface Deviation** | 0.01mm | Balance of detail vs. size |
| **Normal Deviation** | 15° | Default usually fine |
| **Maximum Edge Length** | Keep unchecked | Unless smoothing needed |

!!! tip "File Size vs. Quality"
    Start with High refinement. If file is too large (>50MB), reduce to Medium.

### 2.3 Save File

1. Choose save location (e.g., `My Documents/3D Prints/`)
2. Use descriptive filename: `part-name-v1.stl`
3. Click **OK** to export

## Step 3: Import into Bambu Studio

### 3.1 Launch Bambu Studio

1. Open Bambu Studio
2. Ensure correct printer profile is selected
3. Check filament type is set

### 3.2 Import STL File

**Method 1: Drag and Drop**
- Drag `part-name-v1.stl` directly into Bambu Studio window

**Method 2: File Menu**
1. Click **File** → **Import** → **Import STL**
2. Navigate to saved STL file
3. Click **Open**

### 3.3 Position on Build Plate

1. Model appears on build plate
2. Use tools to position:
   - **Move** (W): Reposition XY location
   - **Rotate** (R): Orient model
   - **Scale** (S): Resize if needed (use with caution!)
3. Use **Arrange** (A) to auto-position

!!! tip "Auto-Orient"
    Right-click model → **Orient** to automatically find best print orientation.

## Step 4: Prepare for Slicing

### 4.1 Generate Supports (if needed)

1. Click **Supports** in right panel
2. Choose:
   - **Tree supports**: Organic, easy to remove
   - **Normal supports**: Traditional grid supports
3. Adjust support density (20-30% typical)

### 4.2 Review Print Settings

| Setting | Recommendation | Notes |
|---------|---------------|-------|
| **Layer Height** | 0.2mm | Standard quality |
| **Infill** | 15-20% | Functional parts |
| **Wall Loops** | 3-4 | Good strength |
| **Top/Bottom Layers** | 4-5 | Solid surface |

### 4.3 Slice Model

1. Click **Slice Plate** button
2. Wait for slicing to complete
3. Review in preview mode:
   - Scrub timeline to check layers
   - Look for issues (overhangs, bridges)

## Step 5: Final Checks

### 5.1 Estimated Time and Material

- Check print time (shown in bottom right)
- Verify filament usage is acceptable
- Note estimated cost

### 5.2 Preview Print Path

1. Switch to **Preview** tab
2. Use timeline slider to inspect layers
3. Check for:
   - Proper support placement
   - No unexpected gaps or errors
   - Clean first layer

## Step 6: Send to Printer

### For Network-Connected Printers

1. Click **Print Plate** button
2. Select your printer from list
3. Confirm and send

### For SD Card/USB

1. Click **Export G-code**
2. Save to SD card or USB drive
3. Insert into printer and select file

## Troubleshooting

### Model doesn't import correctly

- **Possible cause**: Non-manifold geometry in F360
- **Solution**: Use **Mesh** → **Repair** in F360 before export

### File size too large

- **Possible cause**: High refinement setting
- **Solution**: Re-export with Medium refinement or increase surface deviation to 0.05mm

### Poor surface quality

- **Possible cause**: Low refinement or high surface deviation
- **Solution**: Re-export with High refinement and 0.01mm surface deviation

## Best Practices

!!! success "Workflow Tips"
    - Keep original F360 file as source of truth
    - Version your STL exports (v1, v2, etc.)
    - Export multiple orientations if trying different print angles
    - Save Bambu Studio project files (`.3mf`) to preserve settings

!!! warning "Units Check"
    Verify units in F360 match Bambu Studio (usually mm). Check model dimensions after import!

---

**Next Steps**: Print your model and iterate on design as needed!
EOF
```

### Update Navigation Again

```yaml
nav:
  - Home: index.md
  - Fusion 360:
      - Keyboard Shortcuts: fusion360/keyboard-shortcuts.md
      - Export to Bambu Studio: fusion360/export-to-bambu.md
```

---

## Building for Production

### Build Static Site

```bash
# Generate production-ready site
mkdocs build --strict

# Output is in site/ directory
# Deploy contents of site/ to your hosting provider
```

### Test Build Locally

```bash
# Build site
mkdocs build

# Serve built site (no auto-reload)
cd site
python -m http.server 8000

# Open http://localhost:8000
```

---

## Deployment Options

### Option 1: GitHub Pages (Recommended)

#### Setup GitHub Actions

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy MkDocs Site

on:
  push:
    branches:
      - main

permissions:
  contents: write

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - uses: actions/setup-python@v4
        with:
          python-version: 3.11
      
      - name: Install dependencies
        run: |
          pip install mkdocs mkdocs-material
      
      - name: Deploy to GitHub Pages
        run: mkdocs gh-deploy --force
```

#### Enable GitHub Pages

1. Go to repository **Settings** → **Pages**
2. Source: **Deploy from a branch**
3. Branch: **gh-pages** (created automatically by workflow)
4. Click **Save**

**Your site will be live at**: `https://yourusername.github.io/kCheatSheet`

### Option 2: Netlify

#### Create `netlify.toml`

```toml
[build]
  command = "pip install mkdocs mkdocs-material && mkdocs build"
  publish = "site"

[build.environment]
  PYTHON_VERSION = "3.11"
```

#### Deploy

1. Sign up at netlify.com
2. Connect your GitHub repository
3. Netlify auto-detects `netlify.toml`
4. Deploy!

### Option 3: Local/Self-Hosted

```bash
# Build site
mkdocs build

# Copy site/ directory to your web server
# Serve with nginx, Apache, or any static file server
```

---

## Customization

### Custom Styling

Create `docs/stylesheets/extra.css`:

```css
/* Custom styles */
:root {
  --md-primary-fg-color: #3f51b5;
}

/* Make tables more compact */
table {
  font-size: 0.9em;
}
```

Reference in `mkdocs.yml`:

```yaml
extra_css:
  - stylesheets/extra.css
```

### Add Logo and Favicon

```yaml
theme:
  name: material
  logo: images/logo.png
  favicon: images/favicon.png
```

### Add Footer Links

```yaml
extra:
  social:
    - icon: fontawesome/brands/github
      link: https://github.com/yourusername/kCheatSheet
    - icon: fontawesome/brands/twitter
      link: https://twitter.com/yourhandle
```

---

## Development Workflow

### Daily Workflow

1. **Start dev server**: `mkdocs serve`
2. **Edit markdown files** in `docs/`
3. **Preview changes** at `http://localhost:8000` (auto-reloads)
4. **Commit changes** when satisfied
5. **Push to main** → Auto-deploys (if GitHub Actions set up)

### Adding New Cheat Sheets

```bash
# 1. Create markdown file
nano docs/category/new-cheat-sheet.md

# 2. Add to navigation in mkdocs.yml
# 3. Save and preview
# 4. Commit and push
```

### Organizing Images

```bash
# Keep images organized by category
docs/images/
├── fusion360/
│   ├── export-dialog.png
│   └── keyboard-shortcuts.png
├── bambu-studio/
└── shared/
    └── logo.png
```

---

## Common Commands

```bash
# Start dev server
mkdocs serve

# Build site (production)
mkdocs build

# Build with strict mode (fail on warnings)
mkdocs build --strict

# Deploy to GitHub Pages
mkdocs gh-deploy --force

# Show MkDocs version
mkdocs --version

# Get help
mkdocs --help
```

---

## Testing

### Manual Testing Checklist

- [ ] Home page loads and displays cheat sheet catalog
- [ ] Click each cheat sheet link → page loads correctly
- [ ] Images display properly (no broken images)
- [ ] Navigation menu works
- [ ] Search functionality works (type in search box)
- [ ] Mobile view is responsive (resize browser)
- [ ] Links open in new tab if external
- [ ] Code blocks have syntax highlighting

### Automated Testing (Optional)

```bash
# Install pytest
pip install pytest

# Run contract tests
pytest tests/
```

---

## Troubleshooting

### `mkdocs: command not found`

**Solution**: Ensure Python's Scripts directory is in PATH, or use:
```bash
python -m mkdocs serve
```

### Page not found errors

**Solution**: Check navigation in `mkdocs.yml` matches actual file paths

### Images not displaying

**Solution**: 
- Verify image paths are relative to markdown file
- Check image files exist at specified locations
- Use `/images/...` for absolute paths from docs root

### Search not working

**Solution**: Ensure `search` plugin is enabled in `mkdocs.yml`:
```yaml
plugins:
  - search
```

### Slow build times

**Solution**: 
- Minimize plugins
- Optimize images (compress before adding)
- Use simpler theme if Material is too heavy

---

## Next Steps

1. ✅ **You now have a working MkDocs site**!
2. **Add more cheat sheets** following the same pattern
3. **Customize theme colors** in `mkdocs.yml`
4. **Set up automated deployment** with GitHub Actions
5. **Share with users** and gather feedback

## Resources

- **MkDocs Documentation**: https://www.mkdocs.org/
- **Material for MkDocs**: https://squidfunk.github.io/mkdocs-material/
- **Markdown Guide**: https://www.markdownguide.org/
- **GitHub Pages Setup**: https://docs.github.com/en/pages

---

**Happy documenting!** 🎉
