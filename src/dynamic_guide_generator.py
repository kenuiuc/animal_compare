#!/usr/bin/env python3
"""
Dynamic Guide Generator
Generates comparison guides for any two animal species
"""
import json
import os
from typing import Dict, List, Optional

class DynamicGuideGenerator:
    """Generate species comparison guides dynamically"""

    def __init__(self):
        pass

    def load_species_config(self) -> dict:
        """Load species configuration"""
        config_path = '../output/reports/species_config.json'

        # Ensure output directories exist
        os.makedirs('../output/reports', exist_ok=True)
        os.makedirs('../output/diagrams', exist_ok=True)
        os.makedirs('../output/images', exist_ok=True)

        if not os.path.exists(config_path):
            raise FileNotFoundError(
                "Species configuration not found! "
                "Please run 'python src/species_input.py' first."
            )

        with open(config_path, 'r') as f:
            return json.load(f)

    def load_download_metadata(self) -> List[dict]:
        """Load download metadata"""
        metadata_path = '../output/reports/download_metadata.json'

        if os.path.exists(metadata_path):
            with open(metadata_path, 'r') as f:
                return json.load(f)
        return []

    def load_cv_verification_results(self) -> dict:
        """Load CV verification results"""
        cv_file = '../output/reports/cv_verification_results.json'
        if os.path.exists(cv_file):
            with open(cv_file, 'r') as f:
                return json.load(f)
        return {}

    def get_image_path_for_species(self, species_name: str, metadata: List[dict]) -> str:
        """Get the relative image path for a species from metadata"""
        for item in metadata:
            if species_name.lower() in item['species'].lower():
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

        # Fallback path
        species_filename = species_name.lower().replace(' ', '_') + '.jpg'
        return f'output/images/{species_filename}'

    def generate_species_description(self, species: dict) -> str:
        """Generate a description section for a species"""
        common_name = species['common_name']
        scientific_name = species.get('scientific_name', 'Unknown')
        animal_class = species.get('class', 'Unknown')
        order = species.get('order', 'Unknown')
        family = species.get('family', 'Unknown')

        # Create description based on class
        if animal_class == 'Mammalia':
            description = self._generate_mammal_description(species)
        elif animal_class == 'Aves':
            description = self._generate_bird_description(species)
        elif animal_class in ['Actinopterygii', 'Chondrichthyes']:
            description = self._generate_fish_description(species)
        elif animal_class == 'Reptilia':
            description = self._generate_reptile_description(species)
        else:
            description = self._generate_generic_description(species)

        return description

    def _generate_mammal_description(self, species: dict) -> str:
        """Generate description for mammals"""
        common_name = species['common_name']
        order = species.get('order', 'Unknown')
        family = species.get('family', 'Unknown')

        # Customize based on order/family
        if order == 'Carnivora':
            if 'Felidae' in family:
                return f"""**Physical Characteristics:**
- **Classification**: Large feline predator
- **Features**: Powerful build, retractable claws, keen eyesight
- **Adaptations**: Evolved for hunting and climbing

**Behavior & Ecology:**
- **Social Structure**: Varies by species (solitary to social groups)
- **Diet**: Carnivorous - primarily hunts other mammals
- **Hunting**: Ambush predator with powerful bite force
- **Territory**: Maintains territorial boundaries

**Habitat:**
- Adaptable to various environments
- Requires sufficient prey availability
- Territory size depends on prey density"""

            elif 'Canidae' in family:
                return f"""**Physical Characteristics:**
- **Classification**: Canine family member
- **Features**: Sharp teeth, excellent hearing and smell
- **Adaptations**: Built for running and pack coordination

**Behavior & Ecology:**
- **Social Structure**: Highly social, often pack-based
- **Diet**: Carnivorous/omnivorous depending on species
- **Hunting**: Coordinated pack hunting strategies
- **Communication**: Complex vocalizations and body language

**Habitat:**
- Highly adaptable to diverse environments
- Range from forests to grasslands
- Some species thrive near human settlements"""

            elif 'Ursidae' in family:
                return f"""**Physical Characteristics:**
- **Classification**: Large omnivorous mammal
- **Features**: Powerful build, excellent climbing ability
- **Adaptations**: Seasonal behavior patterns, fat storage

**Behavior & Ecology:**
- **Social Structure**: Generally solitary except mothers with cubs
- **Diet**: Omnivorous - fish, berries, small mammals
- **Foraging**: Opportunistic feeding, seasonal migrations
- **Hibernation**: Winter dormancy in many species

**Habitat:**
- Forests, mountains, and coastal areas
- Requires large territories
- Seasonal habitat changes for food sources"""

        elif order == 'Proboscidea':
            return f"""**Physical Characteristics:**
- **Classification**: Largest land mammal
- **Features**: Distinctive trunk, large ears, thick skin
- **Adaptations**: Trunk serves multiple functions

**Behavior & Ecology:**
- **Social Structure**: Complex matriarchal societies
- **Diet**: Herbivorous - grasses, fruits, bark
- **Communication**: Infrasonic calls, tactile interactions
- **Intelligence**: Exceptional memory and problem-solving

**Habitat:**
- Savannas, forests, and grasslands
- Requires large areas for foraging
- Water access essential for survival"""

        else:
            # Generic mammal description
            return f"""**Physical Characteristics:**
- **Classification**: Mammalian species
- **Features**: Warm-blooded, fur/hair covering
- **Adaptations**: Specialized for specific ecological niche

**Behavior & Ecology:**
- **Social Structure**: Varies by species
- **Diet**: Determined by ecological adaptations
- **Reproduction**: Live birth, parental care
- **Communication**: Species-specific methods

**Habitat:**
- Adapted to specific environmental conditions
- Range varies by species requirements
- May be territorial or nomadic"""

    def _generate_bird_description(self, species: dict) -> str:
        """Generate description for birds"""
        return f"""**Physical Characteristics:**
- **Classification**: Avian species
- **Features**: Feathers, wings, beak adapted for feeding
- **Adaptations**: Lightweight bones, efficient respiratory system

**Behavior & Ecology:**
- **Flight**: Capabilities vary by species
- **Diet**: Specialized feeding strategies
- **Migration**: Seasonal movement patterns
- **Nesting**: Species-specific breeding behaviors

**Habitat:**
- Aerial and terrestrial environments
- Range varies seasonally
- Nesting site requirements vary"""

    def _generate_fish_description(self, species: dict) -> str:
        """Generate description for fish"""
        return f"""**Physical Characteristics:**
- **Classification**: Aquatic vertebrate
- **Features**: Gills for breathing, fins for propulsion
- **Adaptations**: Streamlined body for water movement

**Behavior & Ecology:**
- **Swimming**: Specialized locomotion in water
- **Diet**: Aquatic food sources
- **Reproduction**: Various spawning strategies
- **Social**: Schooling or solitary behavior

**Habitat:**
- Marine or freshwater environments
- Depth preferences vary by species
- Temperature and oxygen requirements"""

    def _generate_reptile_description(self, species: dict) -> str:
        """Generate description for reptiles"""
        return f"""**Physical Characteristics:**
- **Classification**: Reptilian species
- **Features**: Scales, cold-blooded metabolism
- **Adaptations**: Efficient water conservation

**Behavior & Ecology:**
- **Thermoregulation**: Behavioral temperature control
- **Diet**: Varies widely by species
- **Reproduction**: Egg-laying or live birth
- **Activity**: Often temperature-dependent

**Habitat:**
- Diverse terrestrial environments
- Basking sites for thermoregulation
- Shelter requirements for protection"""

    def _generate_generic_description(self, species: dict) -> str:
        """Generate generic description for unknown classes"""
        return f"""**Physical Characteristics:**
- **Classification**: {species.get('class', 'Unknown')} class member
- **Features**: Specialized adaptations for survival
- **Adaptations**: Evolved for specific ecological niche

**Behavior & Ecology:**
- **Lifestyle**: Adapted to environmental conditions
- **Diet**: Specialized feeding strategies
- **Reproduction**: Species-specific patterns
- **Social**: Varies by ecological pressures

**Habitat:**
- Environment-specific adaptations
- Range determined by resource availability
- Habitat requirements vary by life stage"""

    def generate_comparison_table(self, species1: dict, species2: dict) -> str:
        """Generate a comparison table between two species"""
        table = f"""
| Feature | {species1['common_name']} | {species2['common_name']} |
|---------|-----------|-----------|
| **Scientific Name** | *{species1.get('scientific_name', 'Unknown')}* | *{species2.get('scientific_name', 'Unknown')}* |
| **Class** | {species1.get('class', 'Unknown')} | {species2.get('class', 'Unknown')} |
| **Order** | {species1.get('order', 'Unknown')} | {species2.get('order', 'Unknown')} |
| **Family** | {species1.get('family', 'Unknown')} | {species2.get('family', 'Unknown')} |
| **Genus** | {species1.get('genus', 'Unknown')} | {species2.get('genus', 'Unknown')} |
| **Data Source** | {species1.get('source', 'Unknown').title()} | {species2.get('source', 'Unknown').title()} |
"""

        return table

    def determine_relationship(self, species1: dict, species2: dict) -> str:
        """Determine the evolutionary relationship between two species"""
        # Compare taxonomic levels
        levels = ['kingdom', 'phylum', 'class', 'order', 'family', 'genus', 'species']

        common_level = 'kingdom'
        for level in levels[1:]:  # Skip kingdom since all animals share it
            val1 = species1.get(level, 'Unknown')
            val2 = species2.get(level, 'Unknown')

            if val1 != 'Unknown' and val2 != 'Unknown' and val1 == val2:
                common_level = level
            else:
                break

        relationships = {
            'species': 'These are the same species',
            'genus': 'Very closely related - same genus, different species',
            'family': 'Closely related - same family, different genera',
            'order': 'Moderately related - same order, different families',
            'class': 'Distantly related - same class, different orders',
            'phylum': 'Very distantly related - same phylum, different classes',
            'kingdom': 'Extremely distantly related - only share animal kingdom'
        }

        return relationships.get(common_level, 'Relationship unclear')

    def generate_markdown_guide(self) -> str:
        """Generate the complete markdown guide"""
        # Load all data
        config = self.load_species_config()
        download_metadata = self.load_download_metadata()
        cv_results = self.load_cv_verification_results()

        species1 = config['species1']
        species2 = config['species2']

        print("📄 Generating dynamic comparison guide...")
        print(f"📊 Comparing {species1['common_name']} vs {species2['common_name']}")
        print(f"🔍 Found metadata for {len(download_metadata)} downloaded images")
        print(f"🤖 Found CV results for {len(cv_results)} images")

        # Get dynamic image paths
        image1 = self.get_image_path_for_species(species1['common_name'], download_metadata)
        image2 = self.get_image_path_for_species(species2['common_name'], download_metadata)

        print(f"🖼️ {species1['common_name']} image: {image1}")
        print(f"🖼️ {species2['common_name']} image: {image2}")

        # Determine relationship
        relationship = self.determine_relationship(species1, species2)

        # Generate content
        markdown_content = f"""# Dynamic Species Comparison: {species1['common_name']} vs {species2['common_name']}

*A comprehensive comparison between these two fascinating species*

---

## 📊 Taxonomic Comparison

![Dynamic Family Tree](output/diagrams/dynamic_family_tree.png)

This dynamic family tree shows the evolutionary relationships between **{species1['common_name']}** and **{species2['common_name']}**. The diagram automatically adapts based on the selected species and their taxonomic classification.

![Species Comparison Chart](output/diagrams/dynamic_comparison.png)

---

## 🔍 Species Analysis

### {species1['common_name']} (*{species1.get('scientific_name', 'Unknown')}*)

![{species1['common_name']}]({image1})

{self.generate_species_description(species1)}

---

### {species2['common_name']} (*{species2.get('scientific_name', 'Unknown')}*)

![{species2['common_name']}]({image2})

{self.generate_species_description(species2)}

---

## 🔬 Detailed Comparison

{self.generate_comparison_table(species1, species2)}

---

## 🧬 Evolutionary Relationship

**{relationship}**

{self._generate_relationship_explanation(species1, species2)}

---

## 🌍 Ecological Comparison

### Habitat Preferences
- **{species1['common_name']}**: {self._get_habitat_info(species1)}
- **{species2['common_name']}**: {self._get_habitat_info(species2)}

### Conservation Status
Both species have unique conservation challenges and opportunities based on their ecological requirements and human interactions.

---"""

        # Add CV verification results if available
        if cv_results:
            markdown_content += self._generate_cv_section(cv_results, species1, species2)

        # Add footer
        markdown_content += f"""
---

*This guide was dynamically generated using a combination of taxonomic databases, Wikipedia Commons images, and computer vision verification to ensure accuracy.*

**Data Sources:**
- Taxonomic data: {species1.get('source', 'Multiple').title()} and {species2.get('source', 'Multiple').title()} databases
- Images: Wikipedia Commons (verified via API)
- Computer vision: ResNet-50 and Vision Transformer models
- Comparison framework: Dynamic species analysis system

**Generation Details:**
- Species 1: {species1['common_name']} (*{species1.get('scientific_name', 'Unknown')}*)
- Species 2: {species2['common_name']} (*{species2.get('scientific_name', 'Unknown')}*)
- Generated: Automatically based on user input
- Verification: Computer vision models with confidence scoring

---

**Dynamic Project Features:**
- User can input any two animal species for comparison
- Automatic taxonomic information resolution
- Dynamic family tree generation
- Wikipedia Commons image integration
- Computer vision verification of downloaded images
- Adaptive content generation based on species characteristics
"""

        return markdown_content

    def _generate_relationship_explanation(self, species1: dict, species2: dict) -> str:
        """Generate detailed relationship explanation"""
        class1 = species1.get('class', 'Unknown')
        class2 = species2.get('class', 'Unknown')

        if class1 == class2 and class1 != 'Unknown':
            return f"""Both species belong to the class **{class1}**, indicating they share fundamental characteristics such as body structure, metabolism, and reproductive strategies. This means they evolved from a common ancestor and have similar basic biological systems."""
        else:
            return f"""These species belong to different classes (**{class1}** vs **{class2}**), indicating they represent different major evolutionary lineages with distinct body plans and biological strategies. Their last common ancestor existed much further back in evolutionary history."""

    def _get_habitat_info(self, species: dict) -> str:
        """Get habitat information based on species class and family"""
        animal_class = species.get('class', 'Unknown')
        family = species.get('family', 'Unknown')

        if animal_class == 'Mammalia':
            if 'Felidae' in family:
                return "Diverse habitats from grasslands to forests, requires cover for hunting"
            elif 'Canidae' in family:
                return "Highly adaptable to various environments, from wilderness to urban areas"
            elif 'Ursidae' in family:
                return "Forests, mountains, and coastal areas with seasonal food sources"
            elif 'Elephantidae' in family:
                return "Savannas, grasslands, and forests with water access"
            else:
                return "Varied habitats depending on species-specific requirements"
        elif animal_class == 'Aves':
            return "Aerial and terrestrial environments, seasonal migration patterns"
        elif animal_class in ['Actinopterygii', 'Chondrichthyes']:
            return "Aquatic environments - marine, freshwater, or both"
        else:
            return "Species-specific habitat requirements"

    def _generate_cv_section(self, cv_results: dict, species1: dict, species2: dict) -> str:
        """Generate computer vision verification section"""
        section = f"""
## 🤖 Computer Vision Verification

Our images have been verified using advanced computer vision models to ensure species accuracy:

"""

        for image_path, results in cv_results.items():
            if 'error' in results:
                continue

            species_name = results.get('expected_species', 'Unknown').title()
            verified = results.get('verified', False)
            confidence = results.get('confidence', 0)

            status = "✅ VERIFIED" if verified else "❌ FAILED"

            section += f"""**{species_name}** {status}
- **Confidence Score**: {confidence:.1%}
- **Verification Status**: {"Passed" if verified else "Failed"} computer vision analysis
"""

            # Add model predictions if available
            if results.get('resnet_predictions'):
                top_pred = results['resnet_predictions'][0]
                section += f"- **ResNet-50 Prediction**: {top_pred['label']} ({top_pred['score']:.1%})\n"

            if results.get('vit_predictions'):
                top_pred = results['vit_predictions'][0]
                section += f"- **Vision Transformer Prediction**: {top_pred['label']} ({top_pred['score']:.1%})\n"

            section += "\n"

        return section

def main():
    """Generate the dynamic markdown guide"""
    try:
        generator = DynamicGuideGenerator()
        markdown_content = generator.generate_markdown_guide()

        # Write to the main guide file
        output_file = '../dynamic_species_guide.md'
        with open(output_file, 'w') as f:
            f.write(markdown_content)

        print(f"✅ Generated dynamic species guide: {output_file}")
        print("🔗 All content dynamically generated based on user input!")

        return True

    except FileNotFoundError as e:
        print(f"❌ {e}")
        print("💡 Make sure to run the previous steps first:")
        print("   1. python src/species_input.py")
        print("   2. python src/dynamic_family_tree.py")
        print("   3. python src/dynamic_image_download.py")
        print("   4. python src/dynamic_cv_verification.py")
        return False

    except Exception as e:
        print(f"❌ Error generating guide: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    main()
