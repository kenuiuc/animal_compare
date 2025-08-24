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
    "clean")
        echo "🧹 Cleaning all generated outputs..."
        echo "This will delete:"
        echo "  - All images in output/images/"
        echo "  - All diagrams in output/diagrams/"
        echo "  - All reports in output/reports/"
        echo "  - The canid_species_guide.md file"
        echo ""
        read -p "Are you sure you want to delete all generated content? (y/N): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            echo "🗑️ Deleting generated content..."
            rm -f output/images/* output/diagrams/* output/reports/* canid_species_guide.md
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
        echo "  clean             - Delete all generated outputs"
        echo "  help              - Show this help"
        echo ""
        echo "Examples:"
        echo "  ./run.sh                 # Run complete workflow"
        echo "  ./run.sh reproduce       # Same as above"
        echo "  ./run.sh status          # Check status"
        echo "  ./run.sh diagrams        # Generate diagrams only"
        echo "  ./run.sh guide           # Generate guide only"
        echo "  ./run.sh clean           # Delete all generated content"
        echo ""
        echo "Typical workflow:"
        echo "  ./run.sh clean && ./run.sh reproduce  # Fresh start"
        ;;
    *)
        echo "❌ Unknown command: $1"
        echo "Use './run.sh help' for available commands"
        exit 1
        ;;
esac
