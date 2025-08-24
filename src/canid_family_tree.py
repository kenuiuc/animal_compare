"""
Canid Family Tree Visualization
===============================
This script creates a taxonomic diagram showing the relationships between
foxes, coyotes, and wolves within the Canidae family.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import os

def create_canid_family_tree():
    """Create a comprehensive taxonomic tree for canids"""

    fig, ax = plt.subplots(1, 1, figsize=(16, 12))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 12)
    ax.axis('off')

    # Color scheme
    colors = {
        'kingdom': '#8B4513',     # Brown
        'phylum': '#4682B4',      # Steel Blue
        'class': '#228B22',       # Forest Green
        'order': '#FF8C00',       # Dark Orange
        'family': '#DC143C',      # Crimson
        'subfamily': '#9932CC',   # Dark Orchid
        'genus': '#FF69B4',       # Hot Pink
        'species': '#20B2AA'      # Light Sea Green
    }

    # Title
    ax.text(8, 11.5, 'Taxonomic Classification of Foxes, Coyotes, and Wolves',
            fontsize=20, fontweight='bold', ha='center')

    # Function to create boxes with connections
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

    # Level 1: Kingdom
    create_box(8, 10.5, 3, 0.6, 'Kingdom: Animalia', colors['kingdom'], 12)

    # Level 2: Phylum
    create_box(8, 9.5, 3, 0.6, 'Phylum: Chordata', colors['phylum'], 12)
    draw_line(8, 10.2, 8, 9.8)

    # Level 3: Class
    create_box(8, 8.5, 3, 0.6, 'Class: Mammalia', colors['class'], 12)
    draw_line(8, 9.2, 8, 8.8)

    # Level 4: Order
    create_box(8, 7.5, 3, 0.6, 'Order: Carnivora', colors['order'], 12)
    draw_line(8, 8.2, 8, 7.8)

    # Level 5: Family
    create_box(8, 6.5, 3, 0.6, 'Family: Canidae\n(Dogs, Wolves, Foxes)', colors['family'], 12)
    draw_line(8, 7.2, 8, 6.8)

    # Level 6: Subfamilies
    subfamilies = [
        (4, 5.5, 'Subfamily:\nCaninae\n(True Dogs)'),
        (12, 5.5, 'Subfamily:\nCaninae\n(includes all our species)')
    ]

    # Draw lines from family to subfamilies
    draw_line(8, 6.2, 4, 5.8)
    draw_line(8, 6.2, 12, 5.8)

    create_box(4, 5.5, 2.5, 0.8, 'Subfamily:\nCaninae\n(True Dogs)', colors['subfamily'], 10)
    create_box(12, 5.5, 2.5, 0.8, 'Other Canids\n(Extinct species)', colors['subfamily'], 10)

    # Level 7: Genera within Caninae
    genera_positions = [
        (2, 4, 'Genus:\nVulpes\n(True Foxes)'),
        (6, 4, 'Genus:\nCanis\n(Wolves, Dogs,\nCoyotes)'),
        (10, 4, 'Genus:\nUrocyon\n(Gray Foxes)')
    ]

    # Draw lines from subfamily to genera
    for x, y, text in genera_positions:
        draw_line(4, 5.1, x, 4.4)
        genus_name = text.split('\n')[1]  # Extract genus name for color coding
        create_box(x, y, 2.2, 1, text, colors['genus'], 9)

    # Level 8: Species
    # Vulpes species (foxes)
    vulpes_species = [
        (0.5, 2.5, 'Red Fox\n(V. vulpes)'),
        (2, 2.5, 'Arctic Fox\n(V. lagopus)'),
        (3.5, 2.5, 'Fennec Fox\n(V. zerda)')
    ]

    # Canis species (wolves, coyotes, dogs)
    canis_species = [
        (5, 2.5, 'Gray Wolf\n(C. lupus)'),
        (6.5, 2.5, 'Coyote\n(C. latrans)'),
        (8, 2.5, 'Domestic Dog\n(C. lupus\nfamiliaris)')
    ]

    # Urocyon species (gray foxes)
    urocyon_species = [
        (9.5, 2.5, 'Gray Fox\n(U. cinereoargenteus)'),
        (11, 2.5, 'Island Fox\n(U. littoralis)')
    ]

    # Draw species boxes and connections
    all_species = vulpes_species + canis_species + urocyon_species

    for species_list, genus_x in [(vulpes_species, 2), (canis_species, 6), (urocyon_species, 10)]:
        for x, y, text in species_list:
            draw_line(genus_x, 3.5, x, 2.9)
            create_box(x, y, 1.8, 0.8, text, colors['species'], 8)

    # Add highlighting for our main subjects
    # Highlight boxes for fox, coyote, and wolf
    highlight_species = [
        (2, 2.5, "RED FOX"),  # Representative fox
        (6.5, 2.5, "COYOTE"),
        (5, 2.5, "GRAY WOLF")
    ]

    for x, y, label in highlight_species:
        # Add a highlighted border
        highlight_box = FancyBboxPatch((x-1, y-0.5), 2, 1,
                                     boxstyle="round,pad=0.15",
                                     facecolor='none', edgecolor='red',
                                     linewidth=4, linestyle='--', alpha=0.8)
        ax.add_patch(highlight_box)

    # Add legend
    legend_y = 1.5
    ax.text(0.5, legend_y, 'KEY DIFFERENCES:', fontsize=14, fontweight='bold')

    differences = [
        "• FOXES (Vulpes): Smaller, solitary hunters, omnivorous diet",
        "• COYOTES (Canis latrans): Medium-sized, adaptable, pack or solo hunting",
        "• WOLVES (Canis lupus): Largest, highly social pack hunters, carnivorous",
        "• All belong to Canidae family but different genera and species",
        "• Coyotes and wolves are more closely related (same genus: Canis)",
        "• Foxes are more distantly related (different genus: Vulpes/Urocyon)"
    ]

    for i, diff in enumerate(differences):
        ax.text(0.5, legend_y - 0.3 - (i * 0.2), diff, fontsize=10, ha='left')

    # Add relationship indicators
    ax.text(14, 8, 'RELATIONSHIP\nCLOSENESS:', fontsize=12, fontweight='bold', ha='center')

    # Draw relationship diagram
    rel_y = 7
    create_box(13, rel_y, 1.5, 0.4, 'WOLVES', '#90EE90', 9)
    create_box(15, rel_y, 1.5, 0.4, 'COYOTES', '#90EE90', 9)
    create_box(14, rel_y-1, 1.5, 0.4, 'FOXES', '#FFB6C1', 9)

    # Draw relationship lines
    draw_line(13.75, rel_y-0.2, 14.25, rel_y-0.2, linewidth=4)  # Close relationship
    ax.text(14, rel_y-0.5, 'Very Close\n(Same Genus)', ha='center', fontsize=8)

    draw_line(14, rel_y-0.4, 14, rel_y-0.6, linewidth=2, style='--')  # Distant relationship
    ax.text(14, rel_y-1.4, 'More Distant\n(Different Genus)', ha='center', fontsize=8)

    plt.tight_layout()
    return fig

def create_comparative_chart():
    """Create a comparative characteristics chart"""

    fig, ax = plt.subplots(1, 1, figsize=(14, 8))

    # Data for comparison
    characteristics = ['Size (kg)', 'Pack Behavior', 'Diet Specialization',
                      'Habitat Adaptability', 'Human Interaction']

    # Scores from 1-5 for each characteristic
    wolves = [4.5, 5, 4, 2, 1]  # Large, highly social, carnivorous, specific habitat, avoids humans
    coyotes = [3, 3, 4, 5, 3]   # Medium, flexible social, adaptable diet, very adaptable, moderate interaction
    foxes = [2, 1, 5, 4, 2]     # Small, solitary, omnivorous, adaptable, low interaction

    x = np.arange(len(characteristics))
    width = 0.25

    bars1 = ax.bar(x - width, wolves, width, label='Gray Wolf', color='#4682B4', alpha=0.8)
    bars2 = ax.bar(x, coyotes, width, label='Coyote', color='#DAA520', alpha=0.8)
    bars3 = ax.bar(x + width, foxes, width, label='Red Fox', color='#DC143C', alpha=0.8)

    ax.set_xlabel('Characteristics', fontsize=12, fontweight='bold')
    ax.set_ylabel('Score (1-5)', fontsize=12, fontweight='bold')
    ax.set_title('Comparative Characteristics: Wolves vs Coyotes vs Foxes',
                fontsize=16, fontweight='bold', pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(characteristics, rotation=45, ha='right')
    ax.legend(fontsize=12)
    ax.grid(axis='y', alpha=0.3)

    # Add value labels on bars
    for bars in [bars1, bars2, bars3]:
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                   f'{height}', ha='center', va='bottom', fontweight='bold')

    plt.tight_layout()
    return fig

if __name__ == "__main__":
    # Ensure output directories exist
    os.makedirs('../output/diagrams', exist_ok=True)

    # Create and save the family tree
    fig1 = create_canid_family_tree()
    fig1.savefig('../output/diagrams/canid_family_tree.png',
                dpi=300, bbox_inches='tight', facecolor='white')

    # Create and save the comparison chart
    fig2 = create_comparative_chart()
    fig2.savefig('../output/diagrams/canid_comparison.png',
                dpi=300, bbox_inches='tight', facecolor='white')

    print("✅ Family tree diagram saved as 'output/diagrams/canid_family_tree.png'")
    print("✅ Comparison chart saved as 'output/diagrams/canid_comparison.png'")    # Show the plots
    plt.show()
