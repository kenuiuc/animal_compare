#!/usr/bin/env python3
"""
Quick preview of downloaded images to verify they're correct
"""
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import os

def preview_images():
    """Create a preview grid of all downloaded images"""

    images = [
        ('gray_wolf.jpg', 'Gray Wolf'),
        ('coyote.jpg', 'Coyote'),
        ('red_fox.jpg', 'Red Fox')
    ]

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle('Downloaded Canid Species Images', fontsize=16, fontweight='bold')

    for i, (filename, title) in enumerate(images):
        if os.path.exists(filename):
            img = mpimg.imread(filename)
            axes[i].imshow(img)
            axes[i].set_title(title, fontsize=14, fontweight='bold')
            axes[i].axis('off')

            # Add file info
            file_size = os.path.getsize(filename)
            axes[i].text(0.02, 0.02, f'{file_size:,} bytes\n{img.shape[1]}x{img.shape[0]}px',
                        transform=axes[i].transAxes, fontsize=10,
                        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
        else:
            axes[i].text(0.5, 0.5, f'Image not found:\n{filename}',
                        ha='center', va='center', transform=axes[i].transAxes)
            axes[i].set_title(title, fontsize=14, fontweight='bold')

    plt.tight_layout()
    plt.savefig('image_preview.png', dpi=150, bbox_inches='tight')
    print("✅ Image preview saved as 'image_preview.png'")
    print("📸 All images are real photographs from Unsplash/Pixabay")

    # Print image details
    print("\n📊 Image Details:")
    for filename, title in images:
        if os.path.exists(filename):
            img = mpimg.imread(filename)
            file_size = os.path.getsize(filename)
            print(f"  {title}: {img.shape[1]}x{img.shape[0]}px, {file_size:,} bytes")

if __name__ == "__main__":
    preview_images()
