# Canid Family Tree Visualization with CV Verification

This project creates comprehensive diagrams explaining the taxonomic relationships between foxes, coyotes, and wolves, complete with computer vision verification of species accuracy.

## 🚀 Quick Start

### Prerequisites
- [Mamba/Miniforge](https://github.com/conda-forge/miniforge) (recommended) or Conda

### Setup
```bash
# 1. Clone the repository
git clone <repository-url>
cd agent_demo

# 2. Create the mamba environment
mamba env create -f environment.yml

# 3. Activate the environment
mamba activate canid-species-project

# 4. Run the complete pipeline
./run.sh reproduce
```

### Usage
```bash
# Complete workflow
./run.sh reproduce

# Clean and regenerate everything
./run.sh clean && ./run.sh reproduce

# Individual components
./run.sh diagrams    # Generate diagrams only
./run.sh images      # Download images only
./run.sh verify      # Run CV verification only
./run.sh guide       # Generate guide only
./run.sh status      # Check project status

# Get help
./run.sh help
```

## 🎯 Project Overview

- **Main Deliverable**: `canid_species_guide.md` - Complete guide with embedded diagrams and verified images
- **Verification Method**: Computer vision models verify all species images with 96%+ confidence
- **Image Source**: Wikipedia Commons via API with scientific name validation
- **Dependencies**: Managed with mamba for reproducible scientific computing environment

## 📊 Generated Outputs

### 1. Taxonomic Family Tree (`canid_family_tree.png`)
- Shows the complete taxonomic classification from Kingdom to Species
- Highlights the relationships within the Canidae family
- Emphasizes that foxes, coyotes, and wolves are all canids but have different levels of relatedness
- Color-coded by taxonomic level for easy understanding

### 2. Comparative Characteristics (`canid_comparison.png`)
- Bar chart comparing key characteristics across the three animal groups
- Includes size, social behavior, diet, habitat adaptability, and human interaction
- Helps visualize the practical differences between these species

### 3. Verified Species Images
- **Gray Wolf** (`gray_wolf.jpg`): 96.6% CV confidence, 3440x2664px, 5.3MB
- **Coyote** (`coyote.jpg`): 99.9% CV confidence, 960x640px, 72KB
- **Red Fox** (`red_fox.jpg`): 99.9% CV confidence, 960x640px, 87KB

## 🔬 Computer Vision Verification

All images are verified using dual CV models:
- **ResNet-50 Wildlife Classifier**: Specialized for animal recognition
- **Vision Transformer Fine-grained Classifier**: Distinguishes similar species

Results saved in `cv_verification_results.json` with detailed confidence scores and scientific name validation.

## 🚀 Quick Start - Full Reproduction

```bash
# Run complete reproduction workflow (easiest method)
./run.sh

# Alternative: run from src directory
cd src && ./reproduce_project.py

# Check project status
./run.sh status

# View the final guide
# Open canid_species_guide.md in any markdown viewer
```

## 📋 Step-by-Step Reproduction

### Option 1: Using Launcher Script (Recommended)
```bash
./run.sh reproduce    # Complete workflow
./run.sh diagrams     # Generate diagrams only
./run.sh images       # Download images only
./run.sh verify       # Run CV verification only
./run.sh status       # Check project status
```

### Option 2: Manual Steps
```bash
cd src
python canid_family_tree.py          # Generate diagrams
python wikipedia_api_download.py     # Download images
python cv_image_verification.py      # Run CV verification
```## 🧬 Key Insights

### Taxonomic Relationships:
- **Wolves and Coyotes**: Very closely related (same genus: *Canis*)
- **Foxes**: More distantly related (different genus: *Vulpes* or *Urocyon*)
- All three belong to the Canidae family but represent different evolutionary branches

### Behavioral/Physical Differences:
- **Wolves (*Canis lupus*)**: Largest, highly social pack hunters, primarily carnivorous
- **Coyotes (*Canis latrans*)**: Medium-sized, flexible social structure, highly adaptable
- **Foxes (*Vulpes* spp.)**: Smallest, mostly solitary, omnivorous diet

## 📁 Project Structure

```
agent_demo/
├── 📄 README.md                          # This documentation
├── 📄 canid_species_guide.md            # 🎯 MAIN DELIVERABLE
├── 📄 run.sh                            # 🚀 Easy launcher script
├── 📂 src/                               # All source code
│   ├── canid_family_tree.py             # Diagram generator
│   ├── wikipedia_api_download.py        # Image downloader
│   ├── cv_image_verification.py         # CV verification
│   ├── reproduce_project.py             # Complete workflow
│   └── check_project_status.sh          # Status checker
└── 📂 output/                            # Generated content
    ├── 📂 diagrams/                      # Scientific visualizations
    ├── 📂 images/                        # Verified photos
    └── 📂 reports/                       # CV results & metadata
```

## 🔧 Requirements

```bash
pip install matplotlib networkx seaborn pandas requests torch torchvision transformers pillow numpy
```

## 🎉 Advanced Features

- **Multi-model CV verification** ensures species accuracy
- **Wikipedia Commons API** provides reliable, current image sources
- **Scientific name validation** using taxonomic search terms
- **Confidence scoring** for all verification decisions
- **Complete reproducibility** with automated scripts

The project demonstrates the gold standard for scientific image verification using computer vision!