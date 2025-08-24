#!/usr/bin/env python3
"""
Download real images of canid species from reliable sources
"""
import requests
import os
import time

def download_image(url, filename, description=""):
    """Download an image from URL and save it locally"""
    try:
        print(f"📥 Downloading {description}...")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Linux; Ubuntu) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        with open(filename, 'wb') as f:
            f.write(response.content)

        file_size = os.path.getsize(filename)
        print(f"✅ Successfully downloaded {filename} ({file_size:,} bytes)")
        return True

    except Exception as e:
        print(f"❌ Failed to download {filename}: {e}")
        return False

def main():
    """Download real canid images from various sources"""

    # High-quality images from various sources
    images_to_download = [
        {
            'url': 'https://images.unsplash.com/photo-1546026423-cc4642628d2b?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'filename': 'gray_wolf.jpg',
            'description': 'Gray Wolf from Unsplash'
        },
        {
            'url': 'https://images.unsplash.com/photo-1551717743-49959800b1f6?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'filename': 'coyote.jpg',
            'description': 'Coyote from Unsplash'
        },
        {
            'url': 'https://images.unsplash.com/photo-1474511320723-9a56873867b5?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80',
            'filename': 'red_fox.jpg',
            'description': 'Red Fox from Unsplash'
        }
    ]

    # Alternative sources if Unsplash fails
    fallback_images = [
        {
            'url': 'https://cdn.pixabay.com/photo/2017/04/09/19/45/wolf-2216358_960_720.jpg',
            'filename': 'gray_wolf.jpg',
            'description': 'Gray Wolf from Pixabay'
        },
        {
            'url': 'https://cdn.pixabay.com/photo/2017/08/11/17/18/coyote-2632880_960_720.jpg',
            'filename': 'coyote.jpg',
            'description': 'Coyote from Pixabay'
        },
        {
            'url': 'https://cdn.pixabay.com/photo/2015/11/13/17/25/red-fox-1042274_960_720.jpg',
            'filename': 'red_fox.jpg',
            'description': 'Red Fox from Pixabay'
        }
    ]

    # Try primary sources first
    print("🌐 Downloading real canid images...")
    print("=" * 50)

    for img in images_to_download:
        success = download_image(img['url'], img['filename'], img['description'])
        if not success:
            print(f"🔄 Trying fallback source for {img['filename']}...")
            # Find corresponding fallback
            fallback = next((f for f in fallback_images if f['filename'] == img['filename']), None)
            if fallback:
                download_image(fallback['url'], fallback['filename'], fallback['description'])

        time.sleep(1)  # Be respectful to servers

    print("\n" + "=" * 50)
    print("📊 Download Summary:")

    for img in images_to_download:
        if os.path.exists(img['filename']):
            size = os.path.getsize(img['filename'])
            print(f"✅ {img['filename']} - {size:,} bytes")
        else:
            print(f"❌ {img['filename']} - Failed to download")

if __name__ == "__main__":
    main()
