#!/usr/bin/env python3
"""
Download real images of canid species using Wikipedia Commons API
This script successfully downloaded the verified images that passed CV verification
"""
import requests
import os
import subprocess
import time
import json

def search_wikipedia_images(species_name, search_terms):
    """Search for images on Wikipedia Commons using the API"""
    try:
        # Wikipedia Commons API endpoint
        api_url = "https://commons.wikimedia.org/w/api.php"

        # Try different search strategies
        search_strategies = [
            f'filetype:bitmap {" ".join(search_terms)}',
            f'{search_terms[0]} animal',  # Use scientific name
            f'{search_terms[1] if len(search_terms) > 1 else search_terms[0]}',  # Use common name
            f'"{search_terms[0]}"',  # Exact scientific name match
        ]

        all_results = []

        for strategy in search_strategies:
            params = {
                'action': 'query',
                'format': 'json',
                'list': 'search',
                'srsearch': strategy,
                'srnamespace': 6,  # File namespace
                'srlimit': 5
            }

            response = requests.get(api_url, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()

            if 'query' in data and 'search' in data['query']:
                results = data['query']['search']
                print(f"🔍 Strategy '{strategy}': Found {len(results)} potential images")
                all_results.extend(results)

                # If we have enough results, break
                if len(all_results) >= 5:
                    break
            else:
                print(f"🔍 Strategy '{strategy}': No results")

        # Remove duplicates while preserving order
        seen_titles = set()
        unique_results = []
        for result in all_results:
            if result['title'] not in seen_titles:
                unique_results.append(result)
                seen_titles.add(result['title'])

        if unique_results:
            print(f"🔍 Found {len(unique_results)} unique images for {species_name}")
            for i, result in enumerate(unique_results[:5], 1):
                title = result['title']
                print(f"  {i}. {title}")
            return unique_results[:5]
        else:
            print(f"❌ No images found for {species_name} with any search strategy")
            return []

    except Exception as e:
        print(f"❌ Error searching for {species_name}: {e}")
        return []

def get_image_url_from_title(title):
    """Get the actual image URL from a Wikipedia file title"""
    try:
        api_url = "https://commons.wikimedia.org/w/api.php"

        params = {
            'action': 'query',
            'format': 'json',
            'titles': title,
            'prop': 'imageinfo',
            'iiprop': 'url|size',
            'iiurlwidth': 800  # Request 800px width
        }

        response = requests.get(api_url, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        if 'query' in data and 'pages' in data['query']:
            pages = data['query']['pages']
            for page_id, page_data in pages.items():
                if 'imageinfo' in page_data and page_data['imageinfo']:
                    image_info = page_data['imageinfo'][0]
                    if 'thumburl' in image_info:
                        return image_info['thumburl']
                    elif 'url' in image_info:
                        return image_info['url']

        return None

    except Exception as e:
        print(f"❌ Error getting URL for {title}: {e}")
        return None

def download_and_verify_image(url, filename, description):
    """Download and verify an image"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Linux; Ubuntu) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        print(f"📥 Downloading {description}...")
        print(f"🔗 URL: {url}")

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
            print(f"📄 File info: {file_info}")
            return True
        else:
            if os.path.exists(filename):
                os.remove(filename)
            print(f"❌ Invalid image file: {filename}")
            return False

    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")
        return False

def main():
    """Find and download Wikipedia Commons images using the API"""

    species_info = [
        {
            'name': 'Gray Wolf',
            'filename': '../output/images/gray_wolf.jpg',
            'search_terms': ['Canis lupus', 'gray wolf', 'grey wolf', 'wolf', 'timber wolf', 'wolf portrait', 'wolf animal']
        },
        {
            'name': 'Coyote',
            'filename': '../output/images/coyote.jpg',
            'search_terms': ['Canis latrans', 'coyote', 'prairie wolf']
        },
        {
            'name': 'Red Fox',
            'filename': '../output/images/red_fox.jpg',
            'search_terms': ['Vulpes vulpes', 'red fox', 'fox portrait']
        }
    ]

    print("🌐 Downloading Wikipedia Commons images using API...")
    print("=" * 60)

    successful_downloads = []

    for species in species_info:
        print(f"\n🔍 Searching for {species['name']}...")

        # Search for images
        search_results = search_wikipedia_images(species['name'], species['search_terms'])

        if search_results:
            # Try to download the first few results until we get a working one
            success = False
            for i, result in enumerate(search_results):
                title = result['title']
                print(f"\n📋 Trying: {title}")

                url = get_image_url_from_title(title)
                if url:
                    success = download_and_verify_image(url, species['filename'], f"{species['name']} from {title}")
                    if success:
                        successful_downloads.append({
                            'species': species['name'],
                            'filename': species['filename'],
                            'source_title': title,
                            'url': url
                        })
                        break
                else:
                    print(f"❌ Could not get URL for {title}")

                time.sleep(1)  # Be respectful to Wikipedia

            if not success:
                print(f"❌ Failed to download any working image for {species['name']}")
        else:
            print(f"❌ No search results for {species['name']}")

        time.sleep(2)  # Longer pause between species

    print("\n" + "=" * 60)
    print("📊 Download Results:")
    print("=" * 60)

    for download in successful_downloads:
        filename = download['filename']
        if os.path.exists(filename):
            file_size = os.path.getsize(filename)
            result = subprocess.run(['file', filename], capture_output=True, text=True)
            print(f"✅ {filename}: {file_size:,} bytes")
            print(f"   Source: {download['source_title']}")
            print(f"   {result.stdout.strip()}")
        else:
            print(f"❌ {filename}: Download failed")

    # Ensure output directories exist
    os.makedirs('../output/reports', exist_ok=True)

    # Save download metadata
    with open('../output/reports/download_metadata.json', 'w') as f:
        json.dump(successful_downloads, f, indent=2)

    print(f"\n💾 Download metadata saved to 'output/reports/download_metadata.json'")
    print(f"📈 Successfully downloaded {len(successful_downloads)}/3 images")

if __name__ == "__main__":
    main()
