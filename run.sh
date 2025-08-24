#!/bin/bash
# Launcher script for the Canid Species Project
# Provides easy access to scripts in the src/ directory

echo "🐺 Canid Species Project Launcher"
echo "================================="

case "$1" in
    "reproduce" | "run" | "")
        echo "🚀 Running complete reproduction workflow..."
        cd src && ./reproduce_project.py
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
    "help" | "-h" | "--help")
        echo ""
        echo "Available commands:"
        echo "  reproduce, run     - Run complete reproduction workflow (default)"
        echo "  status, check      - Check project status"
        echo "  diagrams          - Generate diagrams only"
        echo "  images            - Download images only"
        echo "  verify            - Run CV verification only"
        echo "  guide             - Generate markdown guide only"
        echo "  help              - Show this help"
        echo ""
        echo "Examples:"
        echo "  ./run.sh                 # Run complete workflow"
        echo "  ./run.sh reproduce       # Same as above"
        echo "  ./run.sh status          # Check status"
        echo "  ./run.sh diagrams        # Generate diagrams only"
        echo "  ./run.sh guide           # Generate guide only"
        ;;
    *)
        echo "❌ Unknown command: $1"
        echo "Use './run.sh help' for available commands"
        exit 1
        ;;
esac
