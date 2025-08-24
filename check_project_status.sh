#!/bin/bash
# Quick verification script to check current project status

echo "🔍 CANID PROJECT STATUS CHECK"
echo "=============================="

echo ""
echo "📁 Checking required files:"
files=("canid_family_tree.py" "canid_species_guide.md" "wikipedia_api_download.py" "cv_image_verification.py" "reproduce_project.py")

for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        size=$(stat -c%s "$file")
        echo "✅ $file - $size bytes"
    else
        echo "❌ $file - MISSING"
    fi
done

echo ""
echo "🖼️ Checking generated images:"
images=("canid_family_tree.png" "canid_comparison.png" "gray_wolf.jpg" "coyote.jpg" "red_fox.jpg")

for img in "${images[@]}"; do
    if [ -f "$img" ]; then
        size=$(stat -c%s "$img")
        echo "✅ $img - $size bytes"
    else
        echo "❌ $img - MISSING"
    fi
done

echo ""
echo "📄 Checking verification results:"
if [ -f "cv_verification_results.json" ]; then
    echo "✅ CV verification results found"
    echo "📊 Verification summary:"
    grep -E '"verified":|"confidence":|"expected_species":' cv_verification_results.json | head -9
else
    echo "❌ CV verification results missing"
fi

echo ""
echo "🎯 Project completeness check:"
total_files=0
present_files=0

all_required=("canid_family_tree.py" "canid_species_guide.md" "wikipedia_api_download.py" "cv_image_verification.py" "canid_family_tree.png" "canid_comparison.png" "gray_wolf.jpg" "coyote.jpg" "red_fox.jpg" "cv_verification_results.json")

for file in "${all_required[@]}"; do
    total_files=$((total_files + 1))
    if [ -f "$file" ]; then
        present_files=$((present_files + 1))
    fi
done

echo "📈 Files present: $present_files/$total_files"

if [ $present_files -eq $total_files ]; then
    echo "🎉 PROJECT COMPLETE AND READY!"
else
    echo "⚠️ Project incomplete - run reproduce_project.py to regenerate missing files"
fi
