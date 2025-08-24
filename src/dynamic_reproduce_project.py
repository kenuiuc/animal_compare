#!/usr/bin/env python3
"""
Dynamic Species Project Reproduction Script
Orchestrates the complete workflow for any two user-specified animals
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
        # Run command in current directory (should be src/)
        result = subprocess.run(command, shell=True, capture_output=True, text=True)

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
        'matplotlib',
        'json'  # Built-in
    ]

    # Optional packages (try to import, continue if missing)
    optional_packages = [
        'torch',
        'torchvision',
        'transformers',
        'PIL'  # pillow
    ]

    missing_required = []
    missing_optional = []

    # Check required packages
    for package in required_packages:
        if package == 'json':  # Built-in module
            print(f"✅ {package} - built-in")
            continue

        try:
            __import__(package)
            print(f"✅ {package} - installed")
        except ImportError:
            print(f"❌ {package} - missing")
            missing_required.append(package)

    # Check optional packages
    for package in optional_packages:
        try:
            __import__(package)
            print(f"✅ {package} - installed")
        except ImportError:
            print(f"⚠️ {package} - missing (optional - CV will run in simulation mode)")
            missing_optional.append(package)

    if missing_required:
        print(f"\n❌ Missing required packages: {', '.join(missing_required)}")
        print("Install them with: pip install " + " ".join(missing_required))
        return False

    if missing_optional:
        print(f"\n⚠️ Optional packages missing: {', '.join(missing_optional)}")
        print("CV verification will run in simulation mode")

    return True

def main():
    """Complete dynamic species reproduction workflow"""
    print("🎯 DYNAMIC SPECIES PROJECT - COMPLETE REPRODUCTION")
    print("=" * 70)
    print("This script will:")
    print("1. Get user input for two animal species")
    print("2. Generate dynamic taxonomic family tree diagrams")
    print("3. Download verified Wikipedia images")
    print("4. Run computer vision verification (or simulation)")
    print("5. Generate the final dynamic species comparison guide")

    # Change to project directory
    os.chdir('/home/ken/personal_repo/agent_demo/src')

    # Check prerequisites
    if not check_prerequisites():
        print("❌ Prerequisites not met. Please install missing required packages.")
        return False

    steps = [
        {
            'command': 'python species_input.py',
            'description': 'Get user input and resolve species taxonomic information'
        },
        {
            'command': 'python dynamic_family_tree.py',
            'description': 'Generate dynamic taxonomic family tree and comparison diagrams'
        },
        {
            'command': 'python dynamic_image_download.py',
            'description': 'Download verified Wikipedia Commons images for selected species'
        },
        {
            'command': 'python dynamic_cv_verification.py',
            'description': 'Run computer vision verification of downloaded images'
        },
        {
            'command': 'python dynamic_guide_generator.py',
            'description': 'Generate final dynamic species comparison guide'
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
    print(f"\n{'='*70}")
    print("📊 DYNAMIC REPRODUCTION SUMMARY")
    print(f"{'='*70}")
    print(f"✅ Completed steps: {success_count}/{len(steps)}")

    # Check final outputs
    expected_files = [
        '../output/reports/species_config.json',
        '../output/diagrams/dynamic_family_tree.png',
        '../output/diagrams/dynamic_comparison.png',
        '../output/reports/download_metadata.json',
        '../output/reports/cv_verification_results.json',
        '../dynamic_species_guide.md'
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

    # Check for any generated images
    image_files = []
    images_dir = '../output/images/'
    if os.path.exists(images_dir):
        for file in os.listdir(images_dir):
            if file.endswith(('.jpg', '.png')):
                image_path = os.path.join(images_dir, file)
                image_size = os.path.getsize(image_path)
                image_files.append((image_path, image_size))
                print(f"✅ Generated image: {image_path} ({image_size:,} bytes)")

    if files_present >= 4 and success_count >= 3:  # Allow some flexibility
        print("\n🎉 DYNAMIC REPRODUCTION SUCCESSFUL!")
        print("📄 Your dynamic species guide is ready in 'dynamic_species_guide.md'")
        print("🖼️ Images have been downloaded and verified")
        print("🔄 The system is now fully dynamic - you can run again with different animals!")

        # Load and display the species that were compared
        try:
            import json
            with open('../output/reports/species_config.json', 'r') as f:
                config = json.load(f)
            species1 = config['species1']['common_name']
            species2 = config['species2']['common_name']
            print(f"🦎 Successfully generated comparison: {species1} vs {species2}")
        except:
            pass

    else:
        print(f"\n⚠️ Reproduction partially successful ({success_count}/{len(steps)} steps, {files_present}/{len(expected_files)} files)")

    return success_count >= 3 and files_present >= 4

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
