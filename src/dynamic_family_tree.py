#!/usr/bin/env python3
"""
Dynamic Animal Family Tree Visualization
Generates taxonomic diagrams for any two animal species
"""
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import json
import os

class DynamicFamilyTreeGenerator:
    """Generate family trees for any two species"""

    def __init__(self):
        self.colors = {
            'kingdom': '#8B4513',     # Brown
            'phylum': '#4682B4',      # Steel Blue
            'class': '#228B22',       # Forest Green
            'order': '#FF8C00',       # Dark Orange
            'family': '#DC143C',      # Crimson
            'genus': '#9932CC',       # Dark Orchid
            'species': '#20B2AA'      # Light Sea Green
        }

    def load_species_config(self) -> dict:
        """Load species configuration from the input script"""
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

    def find_common_ancestor_level(self, species1: dict, species2: dict) -> str:
        """Find the lowest common taxonomic level between two species"""
        # Define taxonomic hierarchy
        levels = ['kingdom', 'phylum', 'class', 'order', 'family', 'genus']

        common_level = 'kingdom'  # Default to kingdom

        for level in levels:
            val1 = species1.get(level, 'Unknown')
            val2 = species2.get(level, 'Unknown')

            if val1 != 'Unknown' and val2 != 'Unknown' and val1 == val2:
                common_level = level
            else:
                break

        return common_level

    def create_dynamic_family_tree(self, species1: dict, species2: dict) -> plt.Figure:
        """Create a family tree showing relationships between two species"""

        fig, ax = plt.subplots(1, 1, figsize=(16, 12))
        ax.set_xlim(0, 16)
        ax.set_ylim(0, 12)
        ax.axis('off')

        # Dynamic title
        comparison_name = f"{species1['common_name']} vs {species2['common_name']}"
        ax.text(8, 11.5, f'Taxonomic Comparison: {comparison_name}',
                fontsize=20, fontweight='bold', ha='center')

        # Find common ancestor level
        common_level = self.find_common_ancestor_level(species1, species2)
        print(f"🌳 Common ancestor level: {common_level}")

        # Helper functions
        def create_box(x, y, width, height, text, color, fontsize=10):
            box = FancyBboxPatch((x-width/2, y-height/2), width, height,
                                boxstyle="round,pad=0.1",
                                facecolor=color, edgecolor='black', linewidth=2,
                                alpha=0.8)
            ax.add_patch(box)
            ax.text(x, y, text, ha='center', va='center', fontsize=fontsize,
                    fontweight='bold', wrap=True)

        def draw_line(x1, y1, x2, y2, style='-', linewidth=2):
            ax.plot([x1, x2], [y1, y2], style, color='black', linewidth=linewidth)

        # Build the tree structure
        y_positions = {
            'kingdom': 10.5,
            'phylum': 9.5,
            'class': 8.5,
            'order': 7.5,
            'family': 6.5,
            'genus': 5.5,
            'species': 4.5
        }

        # Draw shared levels (up to common ancestor)
        levels = ['kingdom', 'phylum', 'class', 'order', 'family', 'genus']

        for i, level in enumerate(levels):
            y = y_positions[level]

            # Check if this is the divergence point
            val1 = species1.get(level, 'Unknown')
            val2 = species2.get(level, 'Unknown')

            if level == 'kingdom' or (val1 == val2 and val1 != 'Unknown'):
                # Shared level
                text = f"{level.title()}: {val1}"
                create_box(8, y, 4, 0.6, text, self.colors[level], 12)

                # Draw connecting line to previous level
                if i > 0:
                    prev_y = y_positions[levels[i-1]]
                    draw_line(8, prev_y - 0.3, 8, y + 0.3)

            else:
                # Divergence point - create two branches
                if val1 != 'Unknown':
                    text1 = f"{level.title()}: {val1}"
                    create_box(5, y, 3.5, 0.6, text1, self.colors[level], 11)

                    # Connect to shared ancestor
                    if i > 0:
                        prev_y = y_positions[levels[i-1]]
                        draw_line(8, prev_y - 0.3, 5, y + 0.3)

                if val2 != 'Unknown':
                    text2 = f"{level.title()}: {val2}"
                    create_box(11, y, 3.5, 0.6, text2, self.colors[level], 11)

                    # Connect to shared ancestor
                    if i > 0:
                        prev_y = y_positions[levels[i-1]]
                        draw_line(8, prev_y - 0.3, 11, y + 0.3)

                # For subsequent levels, draw separate branches
                for j, (species, x_pos) in enumerate([(species1, 5), (species2, 11)]):
                    for k in range(i+1, len(levels)):
                        next_level = levels[k]
                        next_y = y_positions[next_level]
                        val = species.get(next_level, 'Unknown')

                        if val != 'Unknown':
                            text = f"{next_level.title()}: {val}"
                            create_box(x_pos, next_y, 3.5, 0.6, text, self.colors[next_level], 11)

                            # Connect to previous level
                            if k == i+1:  # First branch level
                                draw_line(x_pos, y - 0.3, x_pos, next_y + 0.3)
                            else:  # Subsequent levels
                                prev_next_y = y_positions[levels[k-1]]
                                draw_line(x_pos, prev_next_y - 0.3, x_pos, next_y + 0.3)

                break  # Stop after first divergence

        # Draw species level
        species_y = y_positions['species']

        # Species 1
        species1_text = f"{species1['common_name']}\n({species1.get('scientific_name', 'Unknown')})"
        create_box(5, species_y, 4, 0.8, species1_text, self.colors['species'], 10)

        # Species 2
        species2_text = f"{species2['common_name']}\n({species2.get('scientific_name', 'Unknown')})"
        create_box(11, species_y, 4, 0.8, species2_text, self.colors['species'], 10)

        # Connect to genus level
        genus_y = y_positions['genus']
        draw_line(5, genus_y - 0.3, 5, species_y + 0.4)
        draw_line(11, genus_y - 0.3, 11, species_y + 0.4)

        # Add relationship analysis
        self._add_relationship_analysis(ax, species1, species2, common_level)

        # Add legend
        self._add_legend(ax, species1, species2)

        plt.tight_layout()
        return fig

    def _add_relationship_analysis(self, ax, species1: dict, species2: dict, common_level: str):
        """Add relationship analysis to the diagram"""
        ax.text(14, 8, 'RELATIONSHIP\nANALYSIS:', fontsize=12, fontweight='bold', ha='center')

        # Determine relationship closeness
        level_closeness = {
            'species': 'Same species',
            'genus': 'Very closely related',
            'family': 'Closely related',
            'order': 'Moderately related',
            'class': 'Distantly related',
            'phylum': 'Very distantly related',
            'kingdom': 'Extremely distantly related'
        }

        relationship = level_closeness.get(common_level, 'Unrelated')

        # Visual representation
        rel_y = 7
        create_box = lambda x, y, w, h, text, color, fs: ax.add_patch(
            FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.1",
                          facecolor=color, edgecolor='black', linewidth=2, alpha=0.8)
        ) or ax.text(x, y, text, ha='center', va='center', fontsize=fs, fontweight='bold')

        # Color based on relationship closeness
        colors = {
            'Same species': '#00FF00',
            'Very closely related': '#90EE90',
            'Closely related': '#FFD700',
            'Moderately related': '#FFA500',
            'Distantly related': '#FF6347',
            'Very distantly related': '#FF4500',
            'Extremely distantly related': '#FF0000'
        }

        color = colors.get(relationship, '#CCCCCC')
        create_box(14, rel_y, 3, 0.6, relationship, color, 10)

        # Add explanation
        ax.text(14, rel_y-1, f'Common ancestor at\n{common_level} level',
                ha='center', fontsize=9, style='italic')

    def _add_legend(self, ax, species1: dict, species2: dict):
        """Add informative legend"""
        legend_y = 2.5
        ax.text(0.5, legend_y, 'COMPARISON INSIGHTS:', fontsize=14, fontweight='bold')

        insights = []

        # Compare classes
        class1 = species1.get('class', 'Unknown')
        class2 = species2.get('class', 'Unknown')

        if class1 == class2 and class1 != 'Unknown':
            insights.append(f"• Both are {class1.lower()}s - same fundamental body plan")
        else:
            insights.append(f"• Different classes: {species1['common_name']} is {class1}, {species2['common_name']} is {class2}")

        # Compare orders
        order1 = species1.get('order', 'Unknown')
        order2 = species2.get('order', 'Unknown')

        if order1 == order2 and order1 != 'Unknown':
            insights.append(f"• Same order ({order1}) - similar ecological roles")
        else:
            insights.append(f"• Different orders: {order1} vs {order2} - different lifestyles")

        # Compare families
        family1 = species1.get('family', 'Unknown')
        family2 = species2.get('family', 'Unknown')

        if family1 == family2 and family1 != 'Unknown':
            insights.append(f"• Same family ({family1}) - very similar characteristics")
        else:
            insights.append(f"• Different families: specialized for different environments")

        # Data source information
        source1 = species1.get('source', 'unknown')
        source2 = species2.get('source', 'unknown')
        insights.append(f"• Data sources: {source1.title()}, {source2.title()}")

        for i, insight in enumerate(insights):
            ax.text(0.5, legend_y - 0.3 - (i * 0.2), insight, fontsize=10, ha='left')

    def create_comparison_chart(self, species1: dict, species2: dict) -> plt.Figure:
        """Create a comparison chart between two species"""

        fig, ax = plt.subplots(1, 1, figsize=(14, 8))

        # Determine characteristics to compare based on class
        class1 = species1.get('class', 'Unknown')
        class2 = species2.get('class', 'Unknown')

        if class1 == 'Mammalia' and class2 == 'Mammalia':
            characteristics = ['Size Category', 'Social Behavior', 'Diet Type', 'Habitat Range', 'Activity Pattern']
            # Placeholder scoring - in real implementation, would lookup actual data
            scores1 = [3, 4, 3, 4, 3]  # Generic mammal scores
            scores2 = [4, 2, 4, 3, 4]  # Generic mammal scores

        elif class1 == 'Aves' or class2 == 'Aves':
            characteristics = ['Flight Ability', 'Migration', 'Social Behavior', 'Diet Specialization', 'Nesting']
            scores1 = [4, 3, 3, 4, 3]
            scores2 = [2, 1, 4, 3, 5]

        else:
            # Generic comparison
            characteristics = ['Body Size', 'Complexity', 'Adaptability', 'Ecological Impact', 'Research Interest']
            scores1 = [3, 4, 3, 3, 4]
            scores2 = [4, 3, 4, 4, 3]

        x = np.arange(len(characteristics))
        width = 0.35

        bars1 = ax.bar(x - width/2, scores1, width, label=species1['common_name'],
                      color='#4682B4', alpha=0.8)
        bars2 = ax.bar(x + width/2, scores2, width, label=species2['common_name'],
                      color='#DC143C', alpha=0.8)

        ax.set_xlabel('Characteristics', fontsize=12, fontweight='bold')
        ax.set_ylabel('Score (1-5)', fontsize=12, fontweight='bold')
        ax.set_title(f'Comparative Analysis: {species1["common_name"]} vs {species2["common_name"]}',
                    fontsize=16, fontweight='bold', pad=20)
        ax.set_xticks(x)
        ax.set_xticklabels(characteristics, rotation=45, ha='right')
        ax.legend(fontsize=12)
        ax.grid(axis='y', alpha=0.3)

        # Add value labels on bars
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                       f'{height}', ha='center', va='bottom', fontweight='bold')

        plt.tight_layout()
        return fig

def main():
    """Generate dynamic family tree diagrams"""
    try:
        generator = DynamicFamilyTreeGenerator()
        config = generator.load_species_config()

        species1 = config['species1']
        species2 = config['species2']

        print(f"🌳 Generating family tree for {species1['common_name']} vs {species2['common_name']}...")

        # Create family tree
        fig1 = generator.create_dynamic_family_tree(species1, species2)
        fig1.savefig('../output/diagrams/dynamic_family_tree.png',
                    dpi=300, bbox_inches='tight', facecolor='white')

        # Create comparison chart
        fig2 = generator.create_comparison_chart(species1, species2)
        fig2.savefig('../output/diagrams/dynamic_comparison.png',
                    dpi=300, bbox_inches='tight', facecolor='white')

        print("✅ Family tree diagram saved as 'output/diagrams/dynamic_family_tree.png'")
        print("✅ Comparison chart saved as 'output/diagrams/dynamic_comparison.png'")

        return True

    except FileNotFoundError as e:
        print(f"❌ {e}")
        print("💡 Run 'python src/species_input.py' first to configure species.")
        return False

    except Exception as e:
        print(f"❌ Error generating diagrams: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    main()
