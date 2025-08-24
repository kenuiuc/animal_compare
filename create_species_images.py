"""
Create placeholder images for the canid species guide
"""
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np

def create_species_placeholder(species_name, color, filename):
    """Create a placeholder image for a species"""
    fig, ax = plt.subplots(1, 1, figsize=(8, 6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # Background
    ax.add_patch(patches.Rectangle((0, 0), 10, 8, facecolor=color, alpha=0.3))

    # Main text
    ax.text(5, 4, species_name, fontsize=24, fontweight='bold',
            ha='center', va='center', color=color)

    # Silhouette-like shape (generic canid outline)
    if 'Wolf' in species_name:
        # Larger, more robust shape for wolf
        body = patches.Ellipse((5, 3.5), 4, 1.5, facecolor=color, alpha=0.7)
        head = patches.Circle((6.8, 4), 0.8, facecolor=color, alpha=0.7)
        ears = [patches.Polygon([(7.2, 4.6), (7.4, 5.2), (7.0, 5.0)], facecolor=color, alpha=0.7),
                patches.Polygon([(6.4, 4.6), (6.6, 5.2), (6.2, 5.0)], facecolor=color, alpha=0.7)]
        tail = patches.Ellipse((2.8, 3.2), 1.5, 0.4, facecolor=color, alpha=0.7)
    elif 'Coyote' in species_name:
        # Medium size, more slender
        body = patches.Ellipse((5, 3.5), 3.5, 1.2, facecolor=color, alpha=0.7)
        head = patches.Circle((6.5, 4), 0.7, facecolor=color, alpha=0.7)
        ears = [patches.Polygon([(6.8, 4.5), (7.0, 5.0), (6.6, 4.8)], facecolor=color, alpha=0.7),
                patches.Polygon([(6.2, 4.5), (6.4, 5.0), (6.0, 4.8)], facecolor=color, alpha=0.7)]
        tail = patches.Ellipse((3.0, 3.2), 1.2, 0.3, facecolor=color, alpha=0.7)
    else:  # Fox
        # Smaller, more compact
        body = patches.Ellipse((5, 3.5), 3, 1, facecolor=color, alpha=0.7)
        head = patches.Circle((6.2, 4), 0.6, facecolor=color, alpha=0.7)
        ears = [patches.Polygon([(6.4, 4.4), (6.6, 4.9), (6.2, 4.7)], facecolor=color, alpha=0.7),
                patches.Polygon([(6.0, 4.4), (6.2, 4.9), (5.8, 4.7)], facecolor=color, alpha=0.7)]
        tail = patches.Ellipse((3.2, 3.2), 1.8, 0.5, facecolor=color, alpha=0.7)  # Bushier tail

    # Add all shapes
    ax.add_patch(body)
    ax.add_patch(head)
    for ear in ears:
        ax.add_patch(ear)
    ax.add_patch(tail)

    # Add some characteristics text
    if 'Wolf' in species_name:
        ax.text(5, 1.5, 'Largest • Social Packs • Apex Predator',
                ha='center', fontsize=12, style='italic')
    elif 'Coyote' in species_name:
        ax.text(5, 1.5, 'Medium Size • Adaptable • Opportunistic',
                ha='center', fontsize=12, style='italic')
    else:
        ax.text(5, 1.5, 'Smallest • Solitary • Omnivorous',
                ha='center', fontsize=12, style='italic')

    plt.tight_layout()
    plt.savefig(filename, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

# Create the three species images
create_species_placeholder('Gray Wolf\n(Canis lupus)', '#4682B4', 'gray_wolf.jpg')
create_species_placeholder('Coyote\n(Canis latrans)', '#DAA520', 'coyote.jpg')
create_species_placeholder('Red Fox\n(Vulpes vulpes)', '#DC143C', 'red_fox.jpg')

print("✅ Created placeholder images:")
print("  - gray_wolf.jpg")
print("  - coyote.jpg")
print("  - red_fox.jpg")
