#!/bin/bash
# Launcher script for the Canid Species Project
# Provides easy access to scripts in the src/ directory

echo "🐺 Canid Species Project Launcher"
echo "================================="

case "$1" in
    "reproduce" | "run" | "")
        echo "🚀 Running complete reproduction workflow..."
        cd src && /home/ken/personal_repo/agent_demo/.venv/bin/python reproduce_project.py
        ;;
    "status" | "check")
        echo "🔍 Checking project status..."
        cd src && ./check_project_status.sh
        ;;
    "diagrams")
        echo "📊 Generating diagrams only..."
        cd src && /home/ken/personal_repo/agent_demo/.venv/bin/python canid_family_tree.py
        ;;
    "images")
        echo "📸 Downloading images only..."
        cd src && /home/ken/personal_repo/agent_demo/.venv/bin/python wikipedia_api_download.py
        ;;
    "verify")
        echo "🔬 Running CV verification only..."
        cd src && /home/ken/personal_repo/agent_demo/.venv/bin/python cv_image_verification.py
        ;;
    "guide")
        echo "📄 Generating markdown guide only..."
        cd src && /home/ken/personal_repo/agent_demo/.venv/bin/python generate_guide.py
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
