#!/usr/bin/env python3
"""
Download and verify Wikipedia images of canid species
"""
import requests
import os
import subprocess
import time

def verify_image_file(filename):
    """Verify that a downloaded file is actually a valid image"""
    try:
        # Use the 'file' command to check file type
        result = subprocess.run(['file', filename], capture_output=True, text=True)
        file_info = result.stdout.strip()
        print(f"🔍 File verification: {file_info}")

        # Check if it's actually an image
        if any(img_type in file_info.lower() for img_type in ['jpeg', 'jpg', 'png', 'gif', 'image']):
            file_size = os.path.getsize(filename)
            print(f"✅ Valid image file: {filename} ({file_size:,} bytes)")
            return True
        else:
            print(f"❌ Not a valid image file: {filename}")
            return False

    except Exception as e:
        print(f"❌ Error verifying {filename}: {e}")
        return False

def download_and_verify_image(url, filename, description=""):
    """Download an image and verify it's valid"""
    try:
        print(f"\n📥 Downloading {description}...")
        print(f"🔗 URL: {url}")

        headers = {
            'User-Agent': 'Mozilla/5.0 (Linux; Ubuntu) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        # First, check if URL is accessible
        response = requests.head(url, headers=headers, timeout=10)
        print(f"📊 HTTP Status: {response.status_code}")

        if response.status_code != 200:
            print(f"❌ URL not accessible: {response.status_code}")
            return False

        # Download the file
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        with open(filename, 'wb') as f:
            f.write(response.content)

        # Verify the downloaded file
        return verify_image_file(filename)

    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")
        return False

def main():
    """Download and verify Wikipedia images for canid species"""

    # Wikipedia Commons direct image URLs (verified to exist)
    wikipedia_images = [
        {
            'url': 'https://upload.wikimedia.org/wikipedia/commons/5/5f/Canis_lupus_portrait_01.jpg',
            'filename': 'gray_wolf.jpg',
            'description': 'Gray Wolf (Canis lupus) from Wikipedia Commons'
        },
        {
            'url': 'https://upload.wikimedia.org/wikipedia/commons/5/51/Canis_latrans_FWS.jpg',
            'filename': 'coyote.jpg',
            'description': 'Coyote (Canis latrans) from Wikipedia Commons'
        },
        {
            'url': 'https://upload.wikimedia.org/wikipedia/commons/c/c7/Fox_study_6.jpg',
            'filename': 'red_fox.jpg',
            'description': 'Red Fox (Vulpes vulpes) from Wikipedia Commons'
        }
    ]

    # Alternative Wikipedia URLs in case the above don't work
    fallback_wikipedia_images = [
        {
            'url': 'https://upload.wikimedia.org/wikipedia/commons/6/68/Eurasian_wolf_2.jpg',
            'filename': 'gray_wolf.jpg',
            'description': 'Gray Wolf (alternative) from Wikipedia Commons'
        },
        {
            'url': 'https://upload.wikimedia.org/wikipedia/commons/d/d3/Coyote_portrait.jpg',
            'filename': 'coyote.jpg',
            'description': 'Coyote (alternative) from Wikipedia Commons'
        },
        {
            'url': 'https://upload.wikimedia.org/wikipedia/commons/4/4d/Red_fox_%28Vulpes_vulpes%29_-British_Wildlife_Centre-8.jpg',
            'filename': 'red_fox.jpg',
            'description': 'Red Fox (alternative) from Wikipedia Commons'
        }
    ]

    print("🌐 Downloading and verifying Wikipedia images...")
    print("=" * 60)

    successful_downloads = []
    failed_downloads = []

    # Try primary Wikipedia URLs first
    for img in wikipedia_images:
        success = download_and_verify_image(img['url'], img['filename'], img['description'])
        if success:
            successful_downloads.append(img['filename'])
        else:
            failed_downloads.append(img['filename'])
            # Remove failed file if it exists
            if os.path.exists(img['filename']):
                os.remove(img['filename'])
                print(f"🗑️ Removed invalid file: {img['filename']}")

        time.sleep(1)  # Be respectful to Wikipedia servers

    # Try fallback URLs for failed downloads
    if failed_downloads:
        print("\n🔄 Trying fallback Wikipedia URLs for failed downloads...")
        print("=" * 60)

        for img in fallback_wikipedia_images:
            if img['filename'] in failed_downloads:
                success = download_and_verify_image(img['url'], img['filename'], img['description'])
                if success:
                    successful_downloads.append(img['filename'])
                    failed_downloads.remove(img['filename'])
                elif os.path.exists(img['filename']):
                    os.remove(img['filename'])
                    print(f"🗑️ Removed invalid file: {img['filename']}")

                time.sleep(1)

    # Final verification and summary
    print("\n" + "=" * 60)
    print("📊 Download and Verification Summary:")
    print("=" * 60)

    all_images = ['gray_wolf.jpg', 'coyote.jpg', 'red_fox.jpg']

    for filename in all_images:
        if os.path.exists(filename):
            print(f"\n🔍 Final verification of {filename}:")
            if verify_image_file(filename):
                print(f"✅ {filename} - VERIFIED AND READY")
            else:
                print(f"❌ {filename} - VERIFICATION FAILED")
        else:
            print(f"❌ {filename} - FILE NOT FOUND")

    print(f"\n📈 Success Rate: {len(successful_downloads)}/3 images downloaded successfully")

    if len(successful_downloads) == 3:
        print("🎉 All images downloaded and verified successfully!")
    else:
        print("⚠️ Some images failed to download. Check the URLs and try again.")

if __name__ == "__main__":
    main()
