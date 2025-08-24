#!/bin/bash
# Enhanced launcher script for the Dynamic Species Project
# Supports both original canid workflow and new dynamic animal comparison

# Environment name
ENV_NAME="canid-species-project"

# Initialize conda/mamba if available
if [ -f "$HOME/miniforge3/etc/profile.d/conda.sh" ]; then
    source "$HOME/miniforge3/etc/profile.d/conda.sh"
fi

# Function to check if mamba environment exists and is activated
check_environment() {
    # Try to find mamba command
    MAMBA_CMD=""
    if command -v mamba >/dev/null 2>&1; then
        MAMBA_CMD="mamba"
    elif [ -f "$HOME/miniforge3/bin/mamba" ]; then
        MAMBA_CMD="$HOME/miniforge3/bin/mamba"
    else
        echo "❌ Mamba not found. Please install mamba/miniforge first."
        echo "   Visit: https://github.com/conda-forge/miniforge"
        exit 1
    fi

    # Test mamba version
    if ! $MAMBA_CMD --version >/dev/null 2>&1; then
        echo "❌ Mamba installation appears to be broken."
        echo "   Please reinstall mamba/miniforge."
        exit 1
    fi

    if [[ "$CONDA_DEFAULT_ENV" != "$ENV_NAME" ]]; then
        echo "⚠️  Mamba environment '$ENV_NAME' is not activated."
        echo "   Please run: mamba activate $ENV_NAME"
        echo "   Or if not created: mamba env create -f environment.yml"
        exit 1
    fi
}

# Function to run python commands in the environment
run_python() {
    python "$@"
}

# Function to render markdown to PDF
render_pdf() {
    echo "📄 Rendering markdown guide to PDF..."

    # Check for both possible guide files
    GUIDE_FILE=""
    if [[ -f "dynamic_species_guide.md" ]]; then
        GUIDE_FILE="dynamic_species_guide.md"
        echo "🎯 Found dynamic species guide"
    elif [[ -f "canid_species_guide.md" ]]; then
        GUIDE_FILE="canid_species_guide.md"
        echo "🐺 Found canid species guide"
    else
        echo "❌ No species guide found!"
        echo "   Please run './run_dynamic.sh reproduce' or './run_dynamic.sh canid' first."
        exit 1
    fi

    # Generate PDF filename
    PDF_FILE="${GUIDE_FILE%.md}.pdf"

    # Use WeasyPrint for PDF generation
    if python -c "import markdown, weasyprint" 2>/dev/null; then
        echo "🔧 Using Python markdown + WeasyPrint for PDF conversion..."
        python -c "
import markdown
import os
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

# Read and convert markdown
with open('$GUIDE_FILE', 'r') as f:
    content = f.read()

# Convert to HTML with extensions
html = markdown.markdown(content, extensions=['tables', 'fenced_code'])

# Add basic styling
css_style = '''
body {
    font-family: -apple-system, BlinkMacSystemFont, \"Segoe UI\", Arial, sans-serif;
    line-height: 1.6;
    max-width: 800px;
    margin: 0 auto;
    padding: 20px;
    color: #333;
}
h1, h2, h3 { color: #2c3e50; }
img {
    max-width: 100%;
    height: auto;
    display: block;
    margin: 10px auto;
    border: 1px solid #ddd;
    border-radius: 4px;
    padding: 5px;
}
table { border-collapse: collapse; width: 100%; margin: 20px 0; }
th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
th { background-color: #f2f2f2; }
code { background-color: #f8f8f8; padding: 2px 4px; border-radius: 3px; }
blockquote {
    border-left: 4px solid #2c3e50;
    padding-left: 20px;
    margin: 20px 0;
    font-style: italic;
}
'''

# Create full HTML document
full_html = f'''<!DOCTYPE html>
<html>
<head>
    <meta charset=\"utf-8\">
    <title>Species Comparison Guide</title>
    <style>{css_style}</style>
</head>
<body>{html}</body>
</html>'''

# Write HTML to temporary file
temp_file = 'temp_guide.html'
with open(temp_file, 'w', encoding='utf-8') as f:
    f.write(full_html)

# Generate PDF
font_config = FontConfiguration()
html_doc = HTML(filename=temp_file)
html_doc.write_pdf('$PDF_FILE', font_config=font_config)

# Clean up
os.remove(temp_file)
print('PDF generated successfully with WeasyPrint and embedded images!')
"
    else
        echo "❌ WeasyPrint not found!"
        echo "   Please install: pip install markdown weasyprint"
        exit 1
    fi

    if [[ -f "$PDF_FILE" ]]; then
        echo "✅ PDF generated successfully: $PDF_FILE"
        echo "📖 Open with any PDF viewer to see the complete guide with images!"
    else
        echo "❌ PDF generation failed."
        exit 1
    fi
}

echo "🦎 Dynamic Species Project Launcher"
echo "===================================="

# Check environment before running any commands (except help)
if [[ "$1" != "help" && "$1" != "-h" && "$1" != "--help" ]]; then
    check_environment
fi

case "$1" in
    "reproduce" | "run" | "")
        echo "🚀 Running dynamic species reproduction workflow..."
        echo "You will be prompted to enter any two animals for comparison!"
        cd src && run_python dynamic_reproduce_project.py
        ;;
    "canid" | "original")
        echo "🐺 Running original canid species workflow..."
        cd src && run_python reproduce_project.py
        ;;
    "input" | "species")
        echo "🎯 Getting species input and resolving taxonomic information..."
        cd src && run_python species_input.py
        ;;
    "tree" | "diagrams")
        echo "🌳 Generating dynamic family tree diagrams..."
        cd src && run_python dynamic_family_tree.py
        ;;
    "images" | "download")
        echo "📸 Downloading species images..."
        cd src && run_python dynamic_image_download.py
        ;;
    "verify" | "cv")
        echo "🔬 Running CV verification..."
        cd src && run_python dynamic_cv_verification.py
        ;;
    "guide" | "generate")
        echo "📄 Generating dynamic species guide..."
        cd src && run_python dynamic_guide_generator.py
        ;;
    "pdf")
        render_pdf
        ;;
    "status" | "check")
        echo "🔍 Checking project status..."
        cd src && ./check_project_status.sh
        echo ""
        echo "🎯 Dynamic project files:"
        for file in "output/reports/species_config.json" "output/diagrams/dynamic_family_tree.png" "dynamic_species_guide.md"; do
            if [ -f "$file" ]; then
                size=$(stat -c%s "$file")
                echo "✅ $file - $size bytes"
            else
                echo "❌ $file - missing"
            fi
        done
        ;;
    "clean")
        echo "🧹 Cleaning all generated outputs..."
        echo "This will delete:"
        echo "  - All images in output/images/"
        echo "  - All diagrams in output/diagrams/"
        echo "  - All reports in output/reports/"
        echo "  - Both canid_species_guide.md and dynamic_species_guide.md files"
        echo "  - All PDF files"
        echo ""
        read -p "Are you sure you want to delete all generated content? (y/N): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            echo "🗑️ Deleting generated content..."
            rm -f output/images/* output/diagrams/* output/reports/*
            rm -f canid_species_guide.md dynamic_species_guide.md
            rm -f *.pdf
            echo "✅ Clean complete! All generated content has been removed."
            echo "💡 Run './run_dynamic.sh reproduce' for dynamic animals or './run_dynamic.sh canid' for original canids."
        else
            echo "❌ Clean operation cancelled."
        fi
        ;;
    "help" | "-h" | "--help")
        echo ""
        echo "🏗️  Setup (first time):"
        echo "  1. Install mamba: https://github.com/conda-forge/miniforge"
        echo "  2. Create environment: mamba env create -f environment.yml"
        echo "  3. Activate environment: mamba activate canid-species-project"
        echo ""
        echo "🦎 DYNAMIC WORKFLOWS (new!):"
        echo "  reproduce, run     - Dynamic species comparison (any 2 animals)"
        echo "  input, species     - Enter species names and resolve taxonomy"
        echo "  tree, diagrams     - Generate dynamic family tree"
        echo "  images, download   - Download species images"
        echo "  verify, cv         - Run CV verification"
        echo "  guide, generate    - Generate comparison guide"
        echo ""
        echo "🐺 ORIGINAL WORKFLOWS:"
        echo "  canid, original    - Run original canid species workflow"
        echo ""
        echo "🔧 UTILITIES:"
        echo "  status, check      - Check project status"
        echo "  pdf               - Render guide to PDF"
        echo "  clean             - Delete all generated outputs"
        echo "  help              - Show this help"
        echo ""
        echo "Examples:"
        echo "  ./run_dynamic.sh                   # Dynamic species comparison"
        echo "  ./run_dynamic.sh reproduce         # Same as above"
        echo "  ./run_dynamic.sh canid             # Original canid workflow"
        echo "  ./run_dynamic.sh input             # Just enter species names"
        echo "  ./run_dynamic.sh status            # Check status"
        echo "  ./run_dynamic.sh pdf               # Generate PDF"
        echo "  ./run_dynamic.sh clean             # Clean all outputs"
        echo ""
        echo "🆕 What's new in Dynamic Mode:"
        echo "  • Enter ANY two animals (lion vs tiger, shark vs dolphin, etc.)"
        echo "  • Automatic taxonomic information resolution"
        echo "  • Dynamic family tree generation"
        echo "  • Adaptive content generation based on animal classes"
        echo "  • Wikipedia Commons integration for any species"
        echo "  • Computer vision verification (or simulation mode)"
        echo ""
        echo "Typical workflows:"
        echo "  ./run_dynamic.sh clean && ./run_dynamic.sh reproduce  # Fresh dynamic comparison"
        echo "  ./run_dynamic.sh canid                                # Original canid workflow"
        ;;
    *)
        echo "❌ Unknown command: $1"
        echo "Use './run_dynamic.sh help' for available commands"
        exit 1
        ;;
esac
