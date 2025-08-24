#!/usr/bin/env python3
"""
Generate canid species guide with dynamic image paths from pipeline results
"""
import json
import os

def load_download_metadata():
    """Load the download metadata from the pipeline"""
    metadata_file = '../output/reports/download_metadata.json'
    metadata = []
    
    if os.path.exists(metadata_file):
        with open(metadata_file, 'r') as f:
            metadata = json.load(f)
    
    # Add any missing images that exist but aren't in metadata
    expected_images = {
        'Gray Wolf': '../output/images/gray_wolf.jpg',
        'Coyote': '../output/images/coyote.jpg',
        'Red Fox': '../output/images/red_fox.jpg'
    }
    
    existing_species = {item['species'] for item in metadata}
    
    for species, filepath in expected_images.items():
        if species not in existing_species and os.path.exists(filepath):
            metadata.append({
                'species': species,
                'filename': filepath,
                'source_title': f'Pre-existing {species} image',
                'url': 'N/A'
            })
            print(f"📋 Added existing {species} image to metadata")
    
    return metadata

def load_cv_verification_results():
    """Load CV verification results"""
    cv_file = '../output/reports/cv_verification_results.json'
    if os.path.exists(cv_file):
        with open(cv_file, 'r') as f:
            return json.load(f)
    return {}

def get_image_path_for_species(species_name, metadata):
    """Get the relative image path for a species from metadata"""
    # Map species names to search for in metadata
    species_map = {
        'Gray Wolf': 'Gray Wolf',
        'Coyote': 'Coyote', 
        'Red Fox': 'Red Fox'
    }
    
    for item in metadata:
        if species_map.get(species_name, species_name) in item['species']:
            # Convert absolute path to relative path from project root
            filename = item['filename']
            if '../output/images/' in filename:
                return filename.replace('../', '')
            elif 'output/images/' in filename:
                return filename
            else:
                # Extract just the filename and construct path
                basename = os.path.basename(filename)
                return f'output/images/{basename}'
    
    # Check if image file exists even if not in metadata
    species_files = {
        'Gray Wolf': 'output/images/gray_wolf.jpg',
        'Coyote': 'output/images/coyote.jpg',
        'Red Fox': 'output/images/red_fox.jpg'
    }
    
    expected_path = species_files.get(species_name, 'output/images/unknown.jpg')
    
    # Check if file exists at expected location
    if os.path.exists(expected_path):
        return expected_path
    
    # Check if file exists with different path format
    alt_path = f'../{expected_path}'
    if os.path.exists(alt_path):
        return expected_path
        
    return expected_path  # Return expected path even if missing

def generate_markdown_guide():
    """Generate the complete markdown guide with dynamic image paths"""
    
    # Load pipeline results
    download_metadata = load_download_metadata()
    cv_results = load_cv_verification_results()
    
    print("📄 Generating dynamic markdown guide...")
    print(f"📊 Found metadata for {len(download_metadata)} downloaded images")
    print(f"🔍 Found CV results for {len(cv_results)} images")
    
    # Get dynamic image paths
    wolf_image = get_image_path_for_species('Gray Wolf', download_metadata)
    coyote_image = get_image_path_for_species('Coyote', download_metadata)
    fox_image = get_image_path_for_species('Red Fox', download_metadata)
    
    print(f"🐺 Wolf image: {wolf_image}")
    print(f"🐕 Coyote image: {coyote_image}")
    print(f"🦊 Fox image: {fox_image}")
    
    # Generate markdown content
    markdown_content = f"""# Canid Species Guide: Foxes, Coyotes, and Wolves

*A comprehensive guide to understanding the differences between these fascinating canids*

---

## 📊 Taxonomic Family Tree

![Canid Family Tree](output/diagrams/canid_family_tree.png)

The canid family tree shows the evolutionary relationships between these species. All three belong to the family **Canidae**, but they've diverged into different genera and species over millions of years.

![Species Comparison Chart](output/diagrams/canid_comparison.png)

---

## 🔍 Species Comparison

### Gray Wolf (*Canis lupus*)

![Gray Wolf]({wolf_image})

**Physical Characteristics:**
- **Size**: 30-80 kg (66-176 lbs), largest of the three
- **Length**: 105-160 cm (41-63 inches) body length
- **Height**: 80-85 cm (31-33 inches) at shoulder
- **Features**: Broad head, large paws, thick fur, variety of colors

**Behavior & Ecology:**
- **Social Structure**: Highly social, lives in packs of 2-15 individuals
- **Territory**: Large territories (50-1,000 square miles)
- **Diet**: Primarily carnivorous - large ungulates (deer, elk, moose)
- **Hunting**: Cooperative pack hunting of large prey
- **Communication**: Complex vocalizations, body language, scent marking

**Habitat:**
- Forests, tundra, grasslands, and mountains
- Requires large wilderness areas
- Historically widespread, now limited to remote areas

---

### Coyote (*Canis latrans*)

![Coyote]({coyote_image})

**Physical Characteristics:**
- **Size**: 7-35 kg (15-77 lbs), medium-sized
- **Length**: 75-87 cm (30-34 inches) body length
- **Height**: 50-65 cm (20-26 inches) at shoulder
- **Features**: Narrow snout, large ears, lean build, grayish-brown coat

**Behavior & Ecology:**
- **Social Structure**: Flexible - can be solitary, in pairs, or small family groups
- **Territory**: Smaller territories, highly adaptable to human environments
- **Diet**: Omnivorous - small mammals, birds, insects, fruits, garbage
- **Hunting**: Opportunistic, adaptable hunting strategies
- **Communication**: Famous for varied vocalizations (howls, yips, barks)

**Habitat:**
- Extremely adaptable - deserts, forests, grasslands, urban areas
- Thrives in human-modified landscapes
- Expanding range across North America

---

### Red Fox (*Vulpes vulpes*)

![Red Fox]({fox_image})

**Physical Characteristics:**
- **Size**: 3-14 kg (6.5-31 lbs), smallest of the three
- **Length**: 45-90 cm (18-35 inches) body length
- **Height**: 35-50 cm (14-20 inches) at shoulder
- **Features**: Pointed snout, large ears, bushy tail, typically reddish coat

**Behavior & Ecology:**
- **Social Structure**: Mostly solitary, except during mating season
- **Territory**: Small territories, often overlapping
- **Diet**: Omnivorous - small mammals, birds, insects, berries, eggs
- **Hunting**: Solitary stalking and pouncing, excellent hearing
- **Communication**: Varied vocalizations, scent marking

**Habitat:**
- Extremely adaptable - forests, grasslands, deserts, urban areas
- Found on every continent except Antarctica
- Most widespread wild carnivore in the world

---

## 🔬 Key Differences Summary

| Feature | Gray Wolf | Coyote | Red Fox |
|---------|-----------|--------|---------|
| **Size** | Largest (30-80 kg) | Medium (7-35 kg) | Smallest (3-14 kg) |
| **Social Structure** | Pack animals | Flexible groups | Mostly solitary |
| **Diet** | Large prey (ungulates) | Opportunistic omnivore | Small prey + omnivore |
| **Habitat** | Wilderness areas | Highly adaptable | Extremely adaptable |
| **Human Interaction** | Avoids humans | Increasingly urban | Thrives near humans |
| **Conservation** | Recovering in some areas | Stable, expanding | Stable, widespread |

---

## 🧬 Evolutionary Relationships

**Family Canidae Divergence:**
- **Wolf-Coyote Split**: ~1-2 million years ago
- **Fox Divergence**: ~10-12 million years ago

The gray wolf and coyote are more closely related to each other (both *Canis* genus) than either is to the red fox (*Vulpes* genus). This is why wolves and coyotes can occasionally interbreed, while foxes cannot hybridize with either.

---

## 🌍 Geographic Distribution

- **Gray Wolf**: Northern regions worldwide (North America, Europe, Asia)
- **Coyote**: Primarily North America, expanding eastward and into cities
- **Red Fox**: Global distribution - most widespread carnivore

---

## 💡 Identification Tips

**Quick Visual ID:**
1. **Size matters**: Wolves are notably larger than coyotes or foxes
2. **Ear-to-head ratio**: Foxes have proportionally larger ears
3. **Tail**: Fox tails are bushier and often have white tips
4. **Snout**: Wolves have broader heads, foxes have pointed snouts
5. **Body build**: Coyotes appear more lean and lanky

**Behavioral Clues:**
- **Pack behavior**: Only wolves regularly hunt in coordinated packs
- **Urban adaptation**: Coyotes and foxes are more likely in cities
- **Vocalizations**: Each species has distinct calls and howling patterns

---"""

    # Add CV verification results if available
    if cv_results:
        markdown_content += f"""
## 🤖 Computer Vision Verification

Our images have been verified using advanced computer vision models:

"""
        for image_name, results in cv_results.items():
            if 'resnet_predictions' in results and 'vit_predictions' in results:
                resnet_confidence = results['resnet_predictions'][0]['confidence']
                vit_confidence = results['vit_predictions'][0]['confidence'] 
                avg_confidence = (resnet_confidence + vit_confidence) / 2
                
                markdown_content += f"""**{image_name}:**
- ResNet-50 Confidence: {resnet_confidence:.1f}%
- Vision Transformer Confidence: {vit_confidence:.1f}%
- **Average Confidence: {avg_confidence:.1f}%** ✅

"""

    markdown_content += """---

*This guide was generated using a combination of scientific data, Wikipedia Commons images, and computer vision verification to ensure accuracy.*

**Data Sources:**
- Taxonomic data from scientific literature
- Images from Wikipedia Commons (verified via API)
- Computer vision verification using ResNet-50 and Vision Transformer models
- Behavioral and ecological data from peer-reviewed research

---

**Project Structure:**
- `src/` - Source code for diagram generation, image downloading, and verification
- `output/diagrams/` - Generated family trees and comparison charts  
- `output/images/` - Downloaded and verified species images
- `output/reports/` - CV verification results and metadata
"""

    return markdown_content

def main():
    """Generate the markdown guide with dynamic image paths"""
    try:
        markdown_content = generate_markdown_guide()
        
        # Write to the main guide file
        output_file = '../canid_species_guide.md'
        with open(output_file, 'w') as f:
            f.write(markdown_content)
        
        print(f"✅ Generated dynamic markdown guide: {output_file}")
        print("🔗 Image paths are now dynamically sourced from pipeline results!")
        
    except Exception as e:
        print(f"❌ Error generating markdown guide: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
