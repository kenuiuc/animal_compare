# Project Structure

This document explains the organized file structure of the Canid Species Project.

## 📁 Directory Organization

```
agent_demo/
├── 📄 README.md                          # Main project documentation
├── 📄 canid_species_guide.md            # 🎯 MAIN DELIVERABLE - Complete species guide
├── 📄 PROJECT_STRUCTURE.md              # This documentation file
├── 📄 run.sh                            # 🚀 LAUNCHER SCRIPT - Easy access to all commands
│
├── 📂 src/                               # 💻 ALL SOURCE CODE
│   ├── canid_family_tree.py             #   Taxonomic diagram generator
│   ├── wikipedia_api_download.py        #   Image downloader with API verification
│   ├── cv_image_verification.py         #   Computer vision species verification
│   ├── reproduce_project.py             #   Complete reproduction workflow script
│   └── check_project_status.sh          #   Project status verification script
│
├── 📂 output/                            # 📊 GENERATED CONTENT
│   ├── 📂 diagrams/                     #   Generated scientific diagrams
│   │   ├── canid_family_tree.png        #     Taxonomic family tree
│   │   └── canid_comparison.png         #     Species comparison chart
│   │
│   ├── 📂 images/                       #   Downloaded & verified images
│   │   ├── gray_wolf.jpg               #     Gray Wolf (96.6% CV confidence)
│   │   ├── coyote.jpg                  #     Coyote (99.9% CV confidence)
│   │   └── red_fox.jpg                 #     Red Fox (99.9% CV confidence)
│   │
│   └── 📂 reports/                      #   Verification & analysis reports
│       ├── cv_verification_results.json #     Detailed CV verification results
│       ├── download_metadata.json       #     Image source metadata
│       └── wikipedia_images_verification.png # Visual verification proof
```

## 🎯 File Categories

### 📄 **Documentation & Main Deliverables**
- `README.md` - Project overview and instructions
- `canid_species_guide.md` - **Primary deliverable** with embedded diagrams and images

### 💻 **Source Code** (`src/`)
All executable scripts and automation tools:
- `canid_family_tree.py` - Creates taxonomic diagrams
- `wikipedia_api_download.py` - Downloads verified images from Wikipedia Commons
- `cv_image_verification.py` - Verifies species using computer vision models
- `reproduce_project.py` - Orchestrates complete workflow
- `check_project_status.sh` - Verifies project completeness

### � **Easy Access** (Root)
- `run.sh` - **Launcher script** providing easy access to all functionality
- Usage: `./run.sh [command]` where command can be:
  - `reproduce` or `run` - Complete workflow (default)
  - `status` or `check` - Project status check
  - `diagrams` - Generate diagrams only
  - `images` - Download images only  
  - `verify` - Run CV verification only
All files created by the source code:

### 📊 **Generated Content** (`output/`)
All files created by the source code:

#### 🖼️ **Diagrams** (`output/diagrams/`)
- Scientific visualizations created by the taxonomy script

#### 📸 **Images** (`output/images/`)
- Real photographs downloaded from Wikipedia Commons
- All images verified using computer vision with high confidence scores

#### 📋 **Reports** (`output/reports/`)
- JSON files with detailed verification results
- Metadata about image sources and download process

### 🔧 **Automation Scripts**
- All scripts moved to `src/` for clean organization
- `run.sh` launcher provides easy access from project root

## 🚀 **Workflow**

1. **Source Code** generates content → **Output directories**
2. **Main guide** references output files with relative paths
3. **Automation scripts** coordinate the entire process
4. **Status checker** verifies completeness

## ✅ **Benefits of This Organization**

- **Clear separation** between code and generated content
- **Version control friendly** - can gitignore output/ while preserving source
- **Reproducible** - running source code regenerates all output files
- **Professional structure** suitable for sharing and collaboration
- **Scalable** - easy to add new species or verification methods

This organization follows software engineering best practices while maintaining scientific rigor!
