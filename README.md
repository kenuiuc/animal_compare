# Dynamic Animal Comparison Project: 2-Species Scientific Pipeline

A comprehensive scientific pipeline that accepts **any 2 animal names** from user input and generates taxonomic visualizations, downloads verified images, and creates dynamic species guides with computer vision validation. Features real Wikipedia API integration and fully reproducible workflows.

## 🎯 Main Deliverable

**`dynamic_species_guide.pdf`** - A dynamically generated comprehensive guide comparing **any 2 user-specified animals** with:
- Real taxonomic data from Wikipedia/Wikidata APIs
- Embedded family tree diagrams showing evolutionary relationships
- Wikipedia Commons images with automatic download
- Computer vision verification using real PyTorch models
- Professional PDF formatting with embedded images

## 🚀 Quick Start

### Prerequisites
- [Mamba/Miniforge](https://github.com/conda-forge/miniforge) (recommended for scientific computing)

### Complete Setup & Execution
```bash
# 1. Clone and enter the repository
git clone <repository-url>
cd agent_demo

# 2. Create the mamba environment (one-time setup)
mamba env create -f environment.yml

# 3. Activate the environment
mamba activate canid-species-project

# 4. Run the dynamic pipeline (enter any 2 animals when prompted)
./run_dynamic.sh reproduce
```

**Example interaction:**
```
Enter first animal name: tiger
Enter second animal name: lion
Generate PDF? (y/n): y

Processing species: tiger vs lion
✓ Species resolution complete
✓ Family tree generated (same genus: Panthera)
✓ Images downloaded (186KB, 231KB)
✓ Computer vision verification complete
✓ PDF guide generated (924KB)
```

## 🔄 Complete Dynamic Workflow Pipeline

The project implements a 5-step scientific pipeline that works with **any 2 animals**:

### **Step 1: Dynamic Species Input & Resolution**
```bash
python src/species_input.py
```
**Process:**
- Accepts any 2 animal names from user input
- Resolves scientific names using real Wikipedia/Wikidata APIs
- Traverses taxonomic hierarchies (up to 30 levels) to extract family, order, class
- Creates species configuration for the pipeline

**Outputs:**
- `output/config/species_config.json` - Complete taxonomic data for both animals

### **Step 2: Dynamic Family Tree Generation**
```bash
python src/dynamic_family_tree.py
```
**Process:**
- Analyzes taxonomic relationship between the 2 species
- Supports cross-class comparisons (mammals vs birds, etc.)
- Generates appropriate family tree visualization
- Adapts to different evolutionary relationships (same genus, different orders, etc.)

**Outputs:**
- `output/diagrams/family_tree.png` - Dynamic family tree
- `output/diagrams/species_comparison.png` - Comparison visualization

### **Step 3: Dynamic Image Download**
```bash
python src/dynamic_image_download.py
```
**Process:**
- Downloads images from Wikipedia Commons API using scientific names
- Implements class-specific search strategies (mammals, birds, reptiles, etc.)
- Quality validation and format verification
- Creates dynamic path mappings for guide generation

**Outputs:**
- `output/images/animal1.jpg` and `output/images/animal2.jpg`
- `output/reports/download_metadata.json` - Dynamic path and source information

### **Step 4: Computer Vision Verification**
```bash
python src/dynamic_cv_verification.py
```
**Process:**
- Uses real PyTorch models (ResNet-50 and Vision Transformer)
- Performs actual species identification (not simulated)
- Reports authentic confidence scores and potential misidentifications
- Validates downloaded images against expected species

**Outputs:**
- `output/reports/cv_verification_results.json` - Real model performance results

### **Step 5: Dynamic Guide Generation**
```bash
python src/dynamic_guide_generator.py
```
**Process:**
- Generates content adapted to the animal classes (mammals, birds, etc.)
- Embeds real taxonomic data from Wikipedia APIs
- Creates scientific comparison based on actual evolutionary relationships
- Produces professional PDF with embedded images

**Final Output:**
- `dynamic_species_guide.pdf` - Professional PDF with complete analysis

## 🎮 Launcher Script Commands

The `run_dynamic.sh` script provides easy access to all functionality:

```bash
# Complete workflows
./run_dynamic.sh reproduce     # Full 5-step pipeline with user input
./run_dynamic.sh clean         # Interactive cleanup of all outputs
./run_dynamic.sh status        # Comprehensive project status

# Individual steps (uses existing species config)
./run_dynamic.sh tree          # Step 2: Generate family tree only
./run_dynamic.sh images        # Step 3: Download images only
./run_dynamic.sh verify        # Step 4: CV verification only
./run_dynamic.sh guide         # Step 5: Generate guide only

# PDF Generation
./run_dynamic.sh pdf           # Generate professional PDF

# Information
./run_dynamic.sh help          # Show all available commands
```

## 🌟 Example Animal Comparisons Tested

### **Same Genus (Close Relatives):**
```bash
# Input: tiger, lion
# Result: Same genus Panthera - detailed behavioral and physical comparisons
```

### **Different Families (Moderate Distance):**
```bash
# Input: red panda, raccoon  
# Result: Different families, same order - convergent evolution analysis
```

### **Different Orders (Distant Relatives):**
```bash
# Input: ostrich, emu
# Result: Different orders, same class - flightless bird evolution
```

### **Cross-Class Comparisons:**
```bash
# Input: dolphin, shark
# Result: Mammal vs fish - convergent aquatic adaptations
```

## 🔍 Why Dynamic Input System?

### **Before (Hardcoded):**
```python
animals = ["wolf", "fox", "coyote"]  # ❌ Fixed to 3 canids only
```

### **After (Dynamic):**
```python
animal1 = input("Enter first animal: ")  # ✅ Any animal
animal2 = input("Enter second animal: ") # ✅ Any animal  
```

### **Key Benefits:**
- ✅ **Universal**: Works with any 2 animals from mammals to birds to fish
- ✅ **Real data**: Fetches actual taxonomic data from Wikipedia/Wikidata APIs
- ✅ **Adaptive**: Content generation adapts to different animal classes
- ✅ **Cross-class**: Supports comparisons across taxonomic boundaries
- ✅ **Authentic AI**: Real computer vision models with genuine results
- ✅ **Reproducible**: Fresh generation ensures consistency
- ✅ **Self-documenting**: Metadata tracks image sources and verification

## 📊 Pipeline Outputs & Status

Check complete project status anytime:
```bash
./run_dynamic.sh status
```

**Example output:**
```
🔍 DYNAMIC ANIMAL PROJECT STATUS CHECK
=====================================

📁 Source files: ✅ 6/6 present  
� Species config: ✅ Tiger vs Lion configured
�🖼️ Generated content: ✅ 7/7 present
📄 Verification results: ✅ Present (ResNet-50: 100% tiger, 85% lion)
🎯 Project completeness: ✅ 12/12 files complete
📄 PDF Output: ✅ 924KB professional document with embedded images
```

## 🧬 Scientific Accuracy Features

### **Real Wikipedia API Integration:**
- **Wikidata taxonomic resolution**: Traverses P171 (parent taxon) relationships  
- **Scientific name extraction**: P225 properties with fallback strategies
- **30-level hierarchy search**: Comprehensive taxonomic classification
- **Multi-strategy mapping**: Handles edge cases and missing data

### **Computer Vision Verification:**
- **Real PyTorch models**: Actual ResNet-50 + Vision Transformer inference
- **Authentic results**: Reports real confidence scores and misidentifications
- **No simulation**: Genuine AI model performance with realistic failures
- **Scientific validation**: Actual species identification capabilities

### **Wikipedia Commons Integration:**
- **Live API search**: Real-time image discovery using scientific names
- **Class-specific strategies**: Adapted search terms for mammals, birds, reptiles
- **Quality validation**: Automatic size, format, and content filtering
- **Source attribution**: Complete provenance tracking with URLs

### **Dynamic Content Generation:**
- **Animal class awareness**: Content adapts to mammals, birds, fish, etc.
- **Evolutionary relationships**: Accurate taxonomic distance analysis
- **Cross-class support**: Handles comparisons across taxonomic boundaries
- **Behavioral data**: Class-appropriate ecological comparisons

## 📁 Project Structure

```
agent_demo/
├── 📄 README.md                          # This comprehensive documentation  
├── 📄 environment.yml                    # Mamba environment specification
├── 📄 run_dynamic.sh                     # 🚀 Dynamic pipeline launcher
├── 📄 .gitignore                        # Excludes generated content
│
├── 📂 src/                               # Source code (tracked in git)
│   ├── species_input.py                 # Step 1: Dynamic species input & resolution  
│   ├── dynamic_family_tree.py           # Step 2: Dynamic family tree generation
│   ├── dynamic_image_download.py        # Step 3: Wikipedia Commons integration
│   ├── dynamic_cv_verification.py       # Step 4: Real computer vision verification
│   ├── dynamic_guide_generator.py       # Step 5: Dynamic guide generation  
│   └── dynamic_reproduce_project.py     # Complete pipeline orchestration
│
├── 📄 dynamic_species_guide.pdf         # 🎯 MAIN DELIVERABLE (generated)
│
└── 📂 output/                            # Generated content (git-ignored)
    ├── 📂 config/
    │   └── species_config.json           # 🔑 Dynamic species configuration
    ├── 📂 diagrams/  
    │   ├── family_tree.png               # Dynamic taxonomic visualization
    │   └── species_comparison.png        # Dynamic comparison chart
    ├── 📂 images/
    │   ├── animal1.jpg                   # First species image (dynamic)
    │   └── animal2.jpg                   # Second species image (dynamic)
    └── 📂 reports/
        ├── download_metadata.json        # Dynamic path and source data
        └── cv_verification_results.json  # Real AI model results
```

## 🔧 Environment Management

### **Why Mamba?**
- **Scientific computing focus**: Optimized for data science packages
- **Faster dependency resolution**: Significantly quicker than conda
- **Better conflict handling**: More reliable environment creation
- **PyTorch integration**: Seamless GPU/CPU package management

### **Environment Details:**
```yaml
name: canid-species-project  
dependencies:
  - python=3.12
  - pytorch, torchvision    # Real computer vision models
  - transformers           # Vision Transformer
  - matplotlib, seaborn    # Scientific visualization
  - networkx              # Graph/tree visualization
  - requests              # Wikipedia/Wikidata API access
  - pillow                # Image processing
  - pandas                # Data handling
  - pip                   # For WeasyPrint PDF generation
  - pip:
    - weasyprint          # Professional PDF generation
```

### **Environment Commands:**
```bash
# Create (one-time)
mamba env create -f environment.yml

# Activate (each session)
mamba activate canid-species-project

# Update (when environment.yml changes)
mamba env update -f environment.yml

# Remove (cleanup)
mamba env remove -n canid-species-project
```

## 🎉 Advanced Features

### **Dynamic Species Resolution:**
```bash
# Handles any animal name input with intelligent taxonomic resolution
tiger → Panthera tigris (Family: Felidae, Order: Carnivora)  
red panda → Ailurus fulgens (Family: Ailuridae, Order: Carnivora)
ostrich → Struthio camelus (Family: Struthionidae, Order: Struthioniformes)
```

### **Cross-Class Analysis:**
```bash
# Supports any taxonomic distance from same species to different kingdoms
./run_dynamic.sh reproduce    # Handles mammals vs birds vs fish vs reptiles
```

### **Clean/Reproduce Workflow:**
```bash
./run_dynamic.sh clean        # Interactive cleanup with confirmation  
./run_dynamic.sh reproduce    # Fresh generation with new animal inputs
```

### **PDF Generation:**
```bash
./run_dynamic.sh pdf          # Generate professional PDF with embedded images
```
**Features:**
- Embedded images (no external file dependencies)
- Dynamic content adapted to animal classes
- Real taxonomic data and CV verification results
- Professional scientific publication formatting

### **Individual Component Testing:**
```bash
./run_dynamic.sh tree && ./run_dynamic.sh status    # Test family tree generation
./run_dynamic.sh images && ./run_dynamic.sh status  # Test image pipeline
./run_dynamic.sh verify && ./run_dynamic.sh status  # Test CV verification
```

### **Real-Time Feedback:**
- Progress indicators during Wikipedia API calls
- Species resolution confirmation with scientific names
- CV model inference progress with actual confidence scores
- PDF generation status with file size reporting

## 🚀 Why This Dynamic Pipeline Design?

1. **Universal Flexibility**: Works with any 2 animals - from insects to whales
2. **Real Scientific Data**: Fetches authentic taxonomic information from Wikipedia/Wikidata APIs
3. **Authentic AI Results**: Uses real PyTorch models with genuine performance characteristics  
4. **Cross-Class Support**: Handles comparisons between any taxonomic groups
5. **Professional Output**: Generates publication-quality PDFs with embedded scientific imagery
6. **Reproducible Science**: Mamba environment ensures consistent dependency management
7. **Adaptive Intelligence**: Content generation adapts to different animal classes and relationships

The project demonstrates modern best practices for dynamic scientific data pipelines with real AI integration!