#!/usr/bin/env python3
"""
Dynamic Wikipedia Image Downloader
Downloads images for any two animal species specified by user
"""
import requests
import os
import subprocess
import time
import json
from typing import List, Dict, Optional

class DynamicImageDownloader:
    """Download images for any animal species"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'DynamicSpeciesProject/1.0 (Educational Research)'
        })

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

    def generate_search_terms(self, species: dict) -> List[str]:
        """Generate search terms for a species"""
        common_name = species['common_name'].lower()
        scientific_name = species.get('scientific_name', '')

        search_terms = [
            f'filetype:bitmap {common_name}',
            f'{scientific_name}' if scientific_name else f'{common_name} animal',
            f'{common_name} animal',
            f'{common_name} wild',
            f'{common_name} portrait',
            f'"{scientific_name}"' if scientific_name else f'"{common_name}"',
        ]

        # Add class-specific terms
        animal_class = species.get('class', '').lower()
        if animal_class == 'mammalia':
            search_terms.extend([
                f'{common_name} mammal',
                f'{common_name} wildlife'
            ])
        elif animal_class == 'aves':
            search_terms.extend([
                f'{common_name} bird',
                f'{common_name} flying'
            ])
        elif animal_class in ['actinopterygii', 'chondrichthyes']:
            search_terms.extend([
                f'{common_name} fish',
                f'{common_name} underwater'
            ])

        return search_terms

    def search_wikipedia_images(self, species: dict) -> List[dict]:
        """Search for images on Wikipedia Commons using the API"""
        try:
            common_name = species['common_name']
            search_terms = self.generate_search_terms(species)

            print(f"🔍 Searching for {common_name} images...")

            # Wikipedia Commons API endpoint
            api_url = "https://commons.wikimedia.org/w/api.php"
            all_results = []

            for strategy in search_terms:
                print(f"  🎯 Strategy: {strategy}")

                params = {
                    'action': 'query',
                    'format': 'json',
                    'list': 'search',
                    'srsearch': strategy,
                    'srnamespace': 6,  # File namespace
                    'srlimit': 5
                }

                response = self.session.get(api_url, params=params, timeout=15)
                response.raise_for_status()
                data = response.json()

                if 'query' in data and 'search' in data['query']:
                    results = data['query']['search']
                    print(f"    ➜ Found {len(results)} potential images")
                    all_results.extend(results)

                    # If we have enough results, break
                    if len(all_results) >= 8:
                        break
                else:
                    print(f"    ➜ No results")

                time.sleep(0.5)  # Be respectful to Wikipedia

            # Remove duplicates while preserving order
            seen_titles = set()
            unique_results = []
            for result in all_results:
                if result['title'] not in seen_titles:
                    unique_results.append(result)
                    seen_titles.add(result['title'])

            if unique_results:
                print(f"🎯 Found {len(unique_results)} unique images for {common_name}")
                for i, result in enumerate(unique_results[:5], 1):
                    title = result['title']
                    print(f"    {i}. {title}")
                return unique_results[:5]
            else:
                print(f"❌ No images found for {common_name} with any search strategy")
                return []

        except Exception as e:
            print(f"❌ Error searching for {species['common_name']}: {e}")
            return []

    def get_image_url_from_title(self, title: str) -> Optional[str]:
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

            response = self.session.get(api_url, params=params, timeout=15)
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

    def download_and_verify_image(self, url: str, filename: str, description: str) -> bool:
        """Download and verify an image"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Linux; Ubuntu) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }

            print(f"📥 Downloading {description}...")
            print(f"🔗 URL: {url}")

            response = self.session.get(url, headers=headers, timeout=30)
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

    def download_species_image(self, species: dict, image_number: int) -> Optional[dict]:
        """Download an image for a specific species"""
        common_name = species['common_name']
        filename = f"../output/images/{common_name.lower().replace(' ', '_')}.jpg"

        # Search for images
        search_results = self.search_wikipedia_images(species)

        if search_results:
            # Try to download the first few results until we get a working one
            for i, result in enumerate(search_results):
                title = result['title']
                print(f"\n📋 Trying: {title}")

                url = self.get_image_url_from_title(title)
                if url:
                    success = self.download_and_verify_image(url, filename, f"{common_name} from {title}")
                    if success:
                        return {
                            'species': common_name,
                            'filename': filename,
                            'source_title': title,
                            'url': url,
                            'scientific_name': species.get('scientific_name', 'Unknown')
                        }
                else:
                    print(f"❌ Could not get URL for {title}")

                time.sleep(1)  # Be respectful to Wikipedia

        print(f"❌ Failed to download any working image for {common_name}")
        return None

    def download_all_images(self) -> List[dict]:
        """Download images for both configured species"""
        config = self.load_species_config()
        species1 = config['species1']
        species2 = config['species2']

        print("🌐 Downloading Wikipedia Commons images for dynamic species...")
        print("=" * 70)

        successful_downloads = []

        for i, species in enumerate([species1, species2], 1):
            print(f"\n🔍 Species {i}/{2}: {species['common_name']}...")

            download_info = self.download_species_image(species, i)
            if download_info:
                successful_downloads.append(download_info)

            time.sleep(2)  # Longer pause between species

        # Results summary
        print("\n" + "=" * 70)
        print("📊 Download Results:")
        print("=" * 70)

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

        # Save download metadata
        metadata_path = '../output/reports/download_metadata.json'
        with open(metadata_path, 'w') as f:
            json.dump(successful_downloads, f, indent=2)

        print(f"\n💾 Download metadata saved to 'output/reports/download_metadata.json'")
        print(f"📈 Successfully downloaded {len(successful_downloads)}/2 images")

        return successful_downloads

def main():
    """Download images for the configured species"""
    try:
        downloader = DynamicImageDownloader()
        results = downloader.download_all_images()

        if len(results) >= 1:
            print("\n🎉 Image download successful!")
            return True
        else:
            print("\n❌ Image download failed!")
            return False

    except FileNotFoundError as e:
        print(f"❌ {e}")
        print("💡 Run 'python src/species_input.py' first to configure species.")
        return False

    except Exception as e:
        print(f"❌ Error downloading images: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    main()
