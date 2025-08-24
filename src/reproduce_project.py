#!/usr/bin/env python3
"""
Complete Reproduction Script for Canid Species Project
This script reproduces the entire workflow from image download to CV verification
"""
import subprocess
import os
import sys

def run_command(command, description):
    """Run a command and print results"""
    print(f"\n{'='*60}")
    print(f"🚀 {description}")
    print(f"{'='*60}")
    print(f"Running: {command}")

    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, cwd='/home/ken/personal_repo/agent_demo/src')

        if result.stdout:
            print("📤 Output:")
            print(result.stdout)

        if result.stderr:
            print("⚠️ Warnings/Errors:")
            print(result.stderr)

        if result.returncode != 0:
            print(f"❌ Command failed with exit code: {result.returncode}")
            return False
        else:
            print("✅ Command completed successfully")
            return True

    except Exception as e:
        print(f"❌ Error running command: {e}")
        return False

def check_prerequisites():
    """Check if all required packages are installed"""
    print("🔍 Checking prerequisites...")

    required_packages = [
        'requests',
        'torch',
        'torchvision',
        'transformers',
        'PIL',  # pillow is imported as PIL
        'matplotlib',
        'networkx',
        'seaborn',
        'pandas'
    ]

    missing_packages = []

    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} - installed")
        except ImportError:
            print(f"❌ {package} - missing")
            missing_packages.append(package)

    if missing_packages:
        print(f"\n⚠️ Missing packages: {', '.join(missing_packages)}")
        print("Install them with: pip install " + " ".join(missing_packages))
        return False

    return True

def main():
    """Complete reproduction workflow"""
    print("🎯 CANID SPECIES PROJECT - COMPLETE REPRODUCTION")
    print("=" * 60)
    print("This script will:")
    print("1. Generate the taxonomic family tree diagrams")
    print("2. Download verified Wikipedia images")
    print("3. Run computer vision verification")
    print("4. Generate the final species guide with dynamic image paths")

    # Change to project directory
    os.chdir('/home/ken/personal_repo/agent_demo/src')

    # Check prerequisites
    if not check_prerequisites():
        print("❌ Prerequisites not met. Please install missing packages.")
        return False

    steps = [
        {
            'command': '/home/ken/personal_repo/agent_demo/.venv/bin/python canid_family_tree.py',
            'description': 'Generate taxonomic family tree and comparison diagrams'
        },
        {
            'command': '/home/ken/personal_repo/agent_demo/.venv/bin/python wikipedia_api_download.py',
            'description': 'Download verified Wikipedia Commons images'
        },
        {
            'command': '/home/ken/personal_repo/agent_demo/.venv/bin/python cv_image_verification.py',
            'description': 'Run computer vision verification of downloaded images'
        },
        {
            'command': '/home/ken/personal_repo/agent_demo/.venv/bin/python generate_guide.py',
            'description': 'Generate final markdown guide with dynamic image paths'
        }
    ]

    success_count = 0

    for i, step in enumerate(steps, 1):
        print(f"\n🔄 STEP {i}/{len(steps)}")
        success = run_command(step['command'], step['description'])
        if success:
            success_count += 1
        else:
            print(f"❌ Step {i} failed. Continuing with next steps...")

    # Final summary
    print(f"\n{'='*60}")
    print("📊 REPRODUCTION SUMMARY")
    print(f"{'='*60}")
    print(f"✅ Completed steps: {success_count}/{len(steps)}")

    # Check final outputs
    expected_files = [
        '../output/diagrams/canid_family_tree.png',
        '../output/diagrams/canid_comparison.png', 
        '../output/images/gray_wolf.jpg',
        '../output/images/coyote.jpg',
        '../output/images/red_fox.jpg',
        '../output/reports/cv_verification_results.json',
        '../canid_species_guide.md'
    ]
    
    print(f"\n📁 Checking output files:")
    files_present = 0
    for filename in expected_files:
        if os.path.exists(filename):
            file_size = os.path.getsize(filename)
            print(f"✅ {filename} ({file_size:,} bytes)")
            files_present += 1
        else:
            print(f"❌ {filename} - missing")

    print(f"\n📈 Output files: {files_present}/{len(expected_files)} present")

    if files_present == len(expected_files) and success_count == len(steps):
        print("\n🎉 REPRODUCTION SUCCESSFUL!")
        print("📄 Your canid species guide is ready in 'canid_species_guide.md'")
        print("🖼️ All images have been verified using computer vision")
        print("📊 View the verification results in 'cv_verification_results.json'")
    else:
        print(f"\n⚠️ Reproduction partially successful ({success_count}/{len(steps)} steps, {files_present}/{len(expected_files)} files)")

    return success_count == len(steps) and files_present == len(expected_files)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
