# Project Structure

This document explains the organi### 🚀 **Easy Access** (Root)
- `run_dynamic.sh` - **Dynamic launcher script** providing easy access to all functionality
- Usage: `./run_dynamic.sh [command]` where command can be:
  - `reproduce` - Complete dynamic workflow with user input (default)
  - `status` - Project status check
  - `tree` - Generate family tree only (uses existing config)
  - `images` - Download images only
  - `verify` - Run CV verification only
  - `guide` - Generate guide only
  - `pdf` - Generate PDF only
  - `clean` - Interactive cleanup

### 📊 **Generated Content** (`output/`)
All files created dynamically by the source code:

#### ⚙️ **Configuration** (`output/config/`)
- `species_config.json` - Dynamic species data with taxonomic information from APIs

#### 🖼️ **Diagrams** (`output/diagrams/`)
- Scientific visualizations created dynamically for any animal pair

#### 📸 **Images** (`output/images/`)
- Real photographs downloaded from Wikipedia Commons for user-specified animals
- All images verified using real PyTorch computer vision models

#### 📋 **Reports** (`output/reports/`)
- JSON files with real AI model verification results
- Metadata about dynamic image sources and API responses

### 🔧 **Dynamic Automation**
- All scripts in `src/` support any 2 animals as input
- `run_dynamic.sh` launcher coordinates the complete pipeline
- Real Wikipedia/Wikidata API integration for taxonomic data
- Authentic computer vision verification with PyTorch models

## 🚀 **Dynamic Workflow**

1. **User Input** → Species resolution via Wikipedia APIs → **Configuration files**
2. **Dynamic Source Code** generates content → **Output directories** 
3. **PDF guide** with embedded images and real taxonomic/CV data
4. **Status checker** verifies dynamic pipeline completeness

## ✅ **Benefits of This Dynamic Organization**

- **Universal flexibility** - works with any 2 animals from any taxonomic groups
- **Real scientific data** - fetches authentic information from Wikipedia/Wikidata APIs
- **Authentic AI results** - uses real PyTorch models with genuine performance
- **Version control friendly** - can gitignore output/ while preserving dynamic source
- **Reproducible** - running source code regenerates all output for new animal pairs
- **Professional structure** suitable for scientific collaboration and publicationtructure of the Dynamic Animal Comparison Project.

## 📁 Directory Organization

```
agent_demo/
├── 📄 README.md                          # Main project documentation
├── 📄 dynamic_species_guide.pdf         # 🎯 MAIN DELIVERABLE - Dynamic species comparison
├── 📄 PROJECT_STRUCTURE.md              # This documentation file  
├── 📄 run_dynamic.sh                    # 🚀 LAUNCHER SCRIPT - Dynamic pipeline access
├── 📄 environment.yml                   # Mamba environment specification
│
├── 📂 src/                               # 💻 ALL SOURCE CODE (Dynamic System)
│   ├── species_input.py                 #   Dynamic species input & Wikipedia resolution
│   ├── dynamic_family_tree.py           #   Dynamic family tree generator (any animals)
│   ├── dynamic_image_download.py        #   Wikipedia Commons API integration
│   ├── dynamic_cv_verification.py       #   Real PyTorch model verification
│   ├── dynamic_guide_generator.py       #   Dynamic guide generation  
│   └── dynamic_reproduce_project.py     #   Complete dynamic workflow orchestration
│
├── 📂 output/                            # 📊 GENERATED CONTENT (Dynamic)
│   ├── 📂 config/                       #   Dynamic species configuration
│   │   └── species_config.json          #     User-specified animals with taxonomic data
│   │
│   ├── 📂 diagrams/                     #   Generated scientific diagrams  
│   │   ├── family_tree.png              #     Dynamic taxonomic family tree
│   │   └── species_comparison.png       #     Dynamic species comparison chart
│   │
│   ├── 📂 images/                       #   Downloaded & verified images
│   │   ├── animal1.jpg                  #     First species (dynamic name)
│   │   └── animal2.jpg                  #     Second species (dynamic name)  
│   │
│   └── 📂 reports/                      #   Verification & analysis reports
│       ├── cv_verification_results.json #     Real AI model results
│       └── download_metadata.json       #     Image source metadata
```

## 🎯 File Categories

### 📄 **Documentation & Main Deliverables**
- `README.md` - Project overview and dynamic system instructions
- `dynamic_species_guide.pdf` - **Primary deliverable** with any 2 user-specified animals

### 💻 **Dynamic Source Code** (`src/`)
All executable scripts for the dynamic 2-animal system:
- `species_input.py` - Accepts any animal names, resolves via Wikipedia/Wikidata APIs
- `dynamic_family_tree.py` - Generates family trees for any animal pair
- `dynamic_image_download.py` - Downloads images from Wikipedia Commons
- `dynamic_cv_verification.py` - Real PyTorch model verification (ResNet-50 + ViT)
- `dynamic_guide_generator.py` - Generates adaptive content for any animal classes
- `dynamic_reproduce_project.py` - Orchestrates complete dynamic workflow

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
