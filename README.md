# Canid Species Project: Dynamic Pipeline with Computer Vision Verification

A comprehensive scientific pipeline that generates taxonomic visualizations, downloads verified images, and creates dynamic species guides with computer vision validation. Features professional mamba environment management and fully reproducible workflows.

## 🎯 Main Deliverable

**`canid_species_guide.md`** - A dynamically generated comprehensive guide comparing Gray Wolves, Coyotes, and Red Foxes with:
- Embedded taxonomic diagrams
- Wikipedia Commons images with dynamic paths
- Computer vision verification results
- Scientific accuracy validation

**`canid_species_guide.pdf`** - Professional PDF version with:
- Embedded high-quality images (no external dependencies)
- Print-ready formatting with proper typography
- Complete taxonomic and verification data
- Generated via WeasyPrint for scientific publishing standards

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

# 4. Run the complete pipeline
./run.sh reproduce
```

That's it! The pipeline will generate everything automatically with dynamic image paths.

## 🔄 Complete Workflow Pipeline

The project implements a 4-step scientific pipeline that generates content dynamically:

### **Step 1: Generate Taxonomic Diagrams**
```bash
python src/canid_family_tree.py
```
**Outputs:**
- `output/diagrams/canid_family_tree.png` - Complete taxonomic tree
- `output/diagrams/canid_comparison.png` - Species comparison chart

### **Step 2: Download Verified Images**
```bash
python src/wikipedia_api_download.py
```
**Process:**
- Searches Wikipedia Commons API using scientific names
- Downloads verified images for Gray Wolf, Coyote, Red Fox
- Creates `output/reports/download_metadata.json` with dynamic path mappings

**Outputs:**
- `output/images/gray_wolf.jpg`
- `output/images/coyote.jpg`
- `output/images/red_fox.jpg`
- `output/reports/download_metadata.json` ← **Key for dynamic paths**

### **Step 3: Computer Vision Verification**
```bash
python src/cv_image_verification.py
```
**Process:**
- Verifies species accuracy using ResNet-50 and Vision Transformer models
- Validates scientific names and confidence scores
- Creates detailed verification reports

**Outputs:**
- `output/reports/cv_verification_results.json`

### **Step 4: Generate Dynamic Guide** ⭐
```bash
python src/generate_guide.py
```
**Dynamic Process:**
1. **Reads pipeline results:**
   ```python
   download_metadata = load_download_metadata()  # Step 2 results
   cv_results = load_cv_verification_results()   # Step 3 results
   ```

2. **Dynamically determines image paths:**
   ```python
   wolf_image = get_image_path_for_species('Gray Wolf', download_metadata)
   coyote_image = get_image_path_for_species('Coyote', download_metadata)
   fox_image = get_image_path_for_species('Red Fox', download_metadata)
   ```

3. **Generates markdown with dynamic content:**
   ```python
   markdown_content = f"""
   ![Gray Wolf]({wolf_image})  # Dynamic path from pipeline!
   ![Coyote]({coyote_image})   # No hardcoded paths!
   ![Red Fox]({fox_image})     # Always current!
   """
   ```

**Final Output:**
- `canid_species_guide.md` ← **Main deliverable with dynamic paths**
- `canid_species_guide.pdf` ← **Professional PDF output with embedded images**

## 🎮 Launcher Script Commands

The `run.sh` script provides easy access to all functionality:

```bash
# Complete workflows
./run.sh reproduce          # Full 4-step pipeline
./run.sh clean              # Interactive cleanup of all outputs
./run.sh status             # Comprehensive project status

# Individual steps
./run.sh diagrams           # Step 1: Generate diagrams only
./run.sh images             # Step 2: Download images only
./run.sh verify             # Step 3: CV verification only
./run.sh guide              # Step 4: Generate guide only

# PDF Generation
./run.sh pdf                # Generate professional PDF from markdown guide

# Information
./run.sh help               # Show all available commands
```

## 🔍 Why Dynamic Paths Matter

### **Before (Hardcoded):**
```markdown
![Gray Wolf](../images/wolf.jpg)  # ❌ Fixed, brittle
```

### **After (Dynamic):**
```markdown
![Gray Wolf](output/images/gray_wolf.jpg)  # ✅ Generated from pipeline
```

### **Key Benefits:**
- ✅ **Always current**: Paths reflect actual pipeline results
- ✅ **No broken links**: Images guaranteed to exist when guide is generated
- ✅ **Flexible sources**: Can adapt to different image sources/formats
- ✅ **Reproducible**: Fresh generation ensures consistency
- ✅ **Self-documenting**: Metadata tracks image sources and verification

## 📊 Pipeline Outputs & Status

Check complete project status anytime:
```bash
./run.sh status
```

**Example output:**
```
🔍 CANID PROJECT STATUS CHECK
==============================

📁 Source files: ✅ 5/5 present
🖼️ Generated content: ✅ 5/5 present
📄 Verification results: ✅ Present
🎯 Project completeness: ✅ 10/10 files complete
📄 PDF Output: ✅ 1.28MB professional document with embedded images
```

## 🧬 Scientific Accuracy Features

### **Computer Vision Verification:**
- **Dual-model validation**: ResNet-50 + Vision Transformer
- **Confidence thresholds**: 95%+ required for acceptance
- **Scientific name validation**: Taxonomic accuracy checking
- **False positive detection**: Rejects misidentified images

### **Wikipedia Commons Integration:**
- **API-based search**: Scientific name + visual characteristics
- **Multiple fallback strategies**: Ensures image availability
- **Source attribution**: Full provenance tracking
- **Quality filtering**: Size, format, and content validation

### **Taxonomic Accuracy:**
- **Current classification**: Based on latest phylogenetic research
- **Proper scientific names**: *Canis lupus*, *Canis latrans*, *Vulpes vulpes*
- **Relationship mapping**: Accurate evolutionary distances
- **Behavioral data**: Peer-reviewed ecological information

## 📁 Project Structure

```
agent_demo/
├── 📄 README.md                          # This comprehensive documentation
├── 📄 environment.yml                    # Mamba environment specification
├── 📄 run.sh                            # 🚀 Professional launcher script
├── 📄 .gitignore                        # Excludes generated content
│
├── 📂 src/                               # Source code (tracked in git)
│   ├── canid_family_tree.py             # Step 1: Diagram generation
│   ├── wikipedia_api_download.py        # Step 2: Image downloading + metadata
│   ├── cv_image_verification.py         # Step 3: Computer vision verification
│   ├── generate_guide.py                # Step 4: Dynamic guide generation
│   └── reproduce_project.py             # Complete pipeline orchestration
│
├── 📄 canid_species_guide.md            # 🎯 MAIN DELIVERABLE (generated)
├── 📄 canid_species_guide.pdf           # 📄 Professional PDF output (generated)
│
└── 📂 output/                            # Generated content (git-ignored)
    ├── 📂 diagrams/
    │   ├── canid_family_tree.png         # Taxonomic visualization
    │   └── canid_comparison.png          # Species comparison chart
    ├── 📂 images/
    │   ├── gray_wolf.jpg                 # Verified species images
    │   ├── coyote.jpg
    │   └── red_fox.jpg
    └── 📂 reports/
        ├── download_metadata.json        # 🔑 Dynamic path source
        └── cv_verification_results.json  # Verification details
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
  - pytorch, torchvision    # Computer vision models
  - transformers           # Vision Transformer
  - matplotlib, seaborn    # Scientific visualization
  - networkx              # Graph/tree visualization
  - requests              # Wikipedia API access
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

### **Clean/Reproduce Workflow:**
```bash
./run.sh clean              # Interactive cleanup with confirmation
./run.sh reproduce          # Fresh generation from scratch
```

### **PDF Generation:**
```bash
./run.sh pdf                # Generate professional PDF with embedded images
```
**Features:**
- Embedded images (no external file dependencies)
- Professional typography and layout
- Print-ready formatting
- Generated via WeasyPrint for scientific publishing

### **Individual Component Testing:**
```bash
./run.sh diagrams && ./run.sh status    # Test diagram generation
./run.sh images && ./run.sh status      # Test image pipeline
```

### **Status Monitoring:**
- Real-time file size tracking
- Completion percentage calculation
- Missing component identification
- Verification status reporting

### **Error Handling:**
- Graceful degradation when components fail
- Detailed error reporting with suggestions
- Automatic fallback for missing dependencies
- Resume capability for interrupted workflows

## 🚀 Why This Pipeline Design?

1. **Reproducibility**: Anyone can regenerate identical results
2. **Transparency**: Full source attribution and verification
3. **Flexibility**: Easy to modify species, add new animals, change sources
4. **Scientific rigor**: Multi-model validation ensures accuracy
5. **Professional deployment**: Mamba environment ensures dependency consistency
6. **Dynamic adaptation**: Pipeline adjusts to available resources and results

The project demonstrates modern best practices for scientific data pipelines with computer vision integration!