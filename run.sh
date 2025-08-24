#!/bin/bash
# Launcher script for the Canid Species Project
# Uses mamba environment for dependency management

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

    # Check if the markdown file exists
    if [[ ! -f "canid_species_guide.md" ]]; then
        echo "❌ canid_species_guide.md not found!"
        echo "   Please run './run.sh guide' first to generate the markdown file."
        exit 1
    fi

    # Check for Python libraries first (most reliable)
    if python -c "import markdown, weasyprint" 2>/dev/null; then
        echo "🔧 Using Python markdown + WeasyPrint for PDF conversion..."
        python -c "
import markdown
import os
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

# Read and convert markdown
with open('canid_species_guide.md', 'r') as f:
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
    <title>Canid Species Guide</title>
    <style>{css_style}</style>
</head>
<body>{html}</body>
</html>'''

# Write HTML to temporary file so WeasyPrint can resolve relative paths
with open('temp_guide.html', 'w', encoding='utf-8') as f:
    f.write(full_html)

# Generate PDF from file (this allows proper image path resolution)
font_config = FontConfiguration()
html_doc = HTML(filename='temp_guide.html')
html_doc.write_pdf('canid_species_guide.pdf', font_config=font_config)

# Clean up temporary file
os.remove('temp_guide.html')

print('PDF generated successfully with WeasyPrint and embedded images!')
"
    # Fallback to basic markdown + pdfkit
    elif python -c "import markdown, pdfkit" 2>/dev/null; then
        echo "🔧 Using Python markdown + pdfkit for PDF conversion..."
        python -c "
import markdown
import pdfkit
with open('canid_species_guide.md', 'r') as f:
    content = f.read()
html = markdown.markdown(content)
full_html = f'<html><head><title>Canid Species Guide</title></head><body>{html}</body></html>'
pdfkit.from_string(full_html, 'canid_species_guide.pdf')
"
    # Check for wkhtmltopdf directly
    elif command -v wkhtmltopdf >/dev/null 2>&1; then
        echo "🔧 Using wkhtmltopdf for PDF conversion..."
        # Convert markdown to HTML first, then to PDF
        if command -v markdown >/dev/null 2>&1; then
            markdown canid_species_guide.md > temp_guide.html
        elif python -c "import markdown" 2>/dev/null; then
            python -c "
import markdown
with open('canid_species_guide.md', 'r') as f:
    content = f.read()
html = markdown.markdown(content)
with open('temp_guide.html', 'w') as f:
    f.write(f'<html><head><title>Canid Species Guide</title></head><body>{html}</body></html>')
"
        else
            echo "❌ No markdown converter found. Installing via pip..."
            pip install markdown
            python -c "
import markdown
with open('canid_species_guide.md', 'r') as f:
    content = f.read()
html = markdown.markdown(content)
with open('temp_guide.html', 'w') as f:
    f.write(f'<html><head><title>Canid Species Guide</title></head><body>{html}</body></html>')
"
        fi
        wkhtmltopdf temp_guide.html canid_species_guide.pdf
        rm -f temp_guide.html
    else
        echo "❌ No PDF conversion tool found!"
        echo ""
        echo "Please install the required Python libraries:"
        echo "  📦 Python libraries (recommended):"
        echo "     pip install markdown weasyprint"
        echo ""
        echo "  📦 Alternative system tools:"
        echo "     sudo apt-get install wkhtmltopdf        # Ubuntu/Debian"
        echo "     brew install wkhtmltopdf                # macOS"
        echo ""
        exit 1
    fi

    if [[ -f "canid_species_guide.pdf" ]]; then
        echo "✅ PDF generated successfully: canid_species_guide.pdf"
        echo "📖 Open with any PDF viewer to see the complete guide with images!"
    else
        echo "❌ PDF generation failed. Check the error messages above."
        exit 1
    fi
}

echo "🐺 Canid Species Project Launcher"
echo "================================="

# Check environment before running any commands
if [[ "$1" != "help" && "$1" != "-h" && "$1" != "--help" ]]; then
    check_environment
fi

case "$1" in
    "reproduce" | "run" | "")
        echo "🚀 Running complete reproduction workflow..."
        cd src && run_python reproduce_project.py
        ;;
    "status" | "check")
        echo "🔍 Checking project status..."
        cd src && ./check_project_status.sh
        ;;
    "diagrams")
        echo "📊 Generating diagrams only..."
        cd src && run_python canid_family_tree.py
        ;;
    "images")
        echo "📸 Downloading images only..."
        cd src && run_python wikipedia_api_download.py
        ;;
    "verify")
        echo "🔬 Running CV verification only..."
        cd src && run_python cv_image_verification.py
        ;;
    "guide")
        echo "📄 Generating markdown guide only..."
        cd src && run_python generate_guide.py
        ;;
    "pdf")
        render_pdf
        ;;
    "clean")
        echo "🧹 Cleaning all generated outputs..."
        echo "This will delete:"
        echo "  - All images in output/images/"
        echo "  - All diagrams in output/diagrams/"
        echo "  - All reports in output/reports/"
        echo "  - The canid_species_guide.md file"
        echo "  - The canid_species_guide.pdf file"
        echo ""
        read -p "Are you sure you want to delete all generated content? (y/N): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            echo "🗑️ Deleting generated content..."
            rm -f output/images/* output/diagrams/* output/reports/* canid_species_guide.md canid_species_guide.pdf
            echo "✅ Clean complete! All generated content has been removed."
            echo "💡 Run './run.sh reproduce' to regenerate everything from scratch."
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
        echo "Available commands:"
        echo "  reproduce, run     - Run complete reproduction workflow (default)"
        echo "  status, check      - Check project status"
        echo "  diagrams          - Generate diagrams only"
        echo "  images            - Download images only"
        echo "  verify            - Run CV verification only"
        echo "  guide             - Generate markdown guide only"
        echo "  pdf               - Render markdown guide to PDF"
        echo "  clean             - Delete all generated outputs"
        echo "  help              - Show this help"
        echo ""
        echo "Examples:"
        echo "  ./run.sh                 # Run complete workflow"
        echo "  ./run.sh reproduce       # Same as above"
        echo "  ./run.sh status          # Check status"
        echo "  ./run.sh diagrams        # Generate diagrams only"
        echo "  ./run.sh guide           # Generate guide only"
        echo "  ./run.sh pdf             # Convert guide to PDF"
        echo "  ./run.sh clean           # Delete all generated content"
        echo ""
        echo "Typical workflow:"
        echo "  ./run.sh clean && ./run.sh reproduce  # Fresh start"
        echo "  ./run.sh guide && ./run.sh pdf        # Generate guide + PDF"
        ;;
    *)
        echo "❌ Unknown command: $1"
        echo "Use './run.sh help' for available commands"
        exit 1
        ;;
esac
