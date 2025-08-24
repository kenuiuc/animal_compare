#!/usr/bin/env python3
"""
Find working Wikipedia Commons URLs for canid species
"""
import requests
import os
import subprocess
import time

def test_wikipedia_url(url, description):
    """Test if a Wikipedia Commons URL is accessible"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Linux; Ubuntu) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.head(url, headers=headers, timeout=10)
        status = response.status_code
        print(f"{'✅' if status == 200 else '❌'} {status} - {description}")
        print(f"    URL: {url}")
        return status == 200
    except Exception as e:
        print(f"❌ ERROR - {description}: {e}")
        return False

def download_and_verify_image(url, filename, description):
    """Download and verify a single image"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Linux; Ubuntu) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        with open(filename, 'wb') as f:
            f.write(response.content)

        # Verify with file command
        result = subprocess.run(['file', filename], capture_output=True, text=True)
        file_info = result.stdout.strip()

        if any(img_type in file_info.lower() for img_type in ['jpeg', 'jpg', 'png', 'image']):
            file_size = os.path.getsize(filename)
            print(f"✅ Downloaded and verified: {filename} ({file_size:,} bytes)")
            return True
        else:
            os.remove(filename)
            print(f"❌ Invalid image file removed: {filename}")
            return False

    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")
        return False

def main():
    """Test multiple Wikipedia Commons URLs and download working ones"""

    print("🔍 Testing Wikipedia Commons URLs...")
    print("=" * 70)

    # Extended list of potential Wikipedia Commons URLs
    candidate_urls = {
        'gray_wolf': [
            'https://upload.wikimedia.org/wikipedia/commons/6/68/Eurasian_wolf_2.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/a/ac/Snarling_gray_wolf.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/f/f8/Canis_lupus_laying.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/9/91/Canis_lupus_qtl1.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/e/e8/Canis_lupus_standing.jpg'
        ],
        'coyote': [
            'https://upload.wikimedia.org/wikipedia/commons/8/8e/Canis_latrans_%281%29.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/3/3e/Canis_latrans_2.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/b/b1/Coyote_in_Yellowstone.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/7/74/Canis_latrans.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/f/f1/Canis_latrans_mearnsi.jpg'
        ],
        'red_fox': [
            'https://upload.wikimedia.org/wikipedia/commons/b/bb/Red_fox_%28Vulpes_vulpes%29.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/f/f0/Vulpes_vulpes_laying_in_snow.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/8/83/Vulpes_vulpes_ssp_fulvus.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/a/a4/Vulpes_vulpes_2_%28Martin_Mecnarowski%29.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/2/2b/Sitting_red_fox.jpg'
        ]
    }

    working_urls = {}

    # Test all URLs first
    for species, urls in candidate_urls.items():
        print(f"\n🐺 Testing {species.replace('_', ' ').title()} URLs:")
        working_urls[species] = []

        for i, url in enumerate(urls, 1):
            if test_wikipedia_url(url, f"{species} option {i}"):
                working_urls[species].append(url)
            time.sleep(0.5)  # Be respectful to Wikipedia

    print("\n" + "=" * 70)
    print("📥 Downloading working images...")
    print("=" * 70)

    # Download the first working URL for each species
    for species in ['gray_wolf', 'coyote', 'red_fox']:
        filename = f"{species}.jpg"

        if working_urls[species]:
            url = working_urls[species][0]  # Use first working URL
            print(f"\n📥 Downloading {species.replace('_', ' ').title()}...")
            download_and_verify_image(url, filename, species)
        else:
            print(f"\n❌ No working URLs found for {species}")

    print("\n" + "=" * 70)
    print("📊 Final Status Check:")
    print("=" * 70)

    for species in ['gray_wolf', 'coyote', 'red_fox']:
        filename = f"{species}.jpg"
        if os.path.exists(filename):
            result = subprocess.run(['file', filename], capture_output=True, text=True)
            file_size = os.path.getsize(filename)
            print(f"✅ {filename}: {file_size:,} bytes")
            print(f"   {result.stdout.strip()}")
        else:
            print(f"❌ {filename}: Not found")

if __name__ == "__main__":
    main()
