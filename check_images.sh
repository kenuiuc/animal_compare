#!/bin/bash
# Simple test to verify all images are present and accessible

echo "🔍 Checking image files..."

images=("canid_family_tree.png" "canid_comparison.png" "gray_wolf.jpg" "coyote.jpg" "red_fox.jpg")

for img in "${images[@]}"; do
    if [ -f "$img" ]; then
        size=$(stat -c%s "$img")
        echo "✅ $img - Size: $size bytes"
    else
        echo "❌ $img - Missing!"
    fi
done

echo ""
echo "📄 Markdown file structure:"
echo "Lines with image references:"
grep -n "!\[.*\](" canid_species_guide.md
