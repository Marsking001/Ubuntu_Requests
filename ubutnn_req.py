import requests
import os
import hashlib
from urllib.parse import urlparse

def get_file_hash(content):
    """Generate MD5 hash for duplicate detection."""
    return hashlib.md5(content).hexdigest()

def is_image_response(response):
    """Check if content is an image based on Content-Type header."""
    content_type = response.headers.get("Content-Type", "")
    return content_type.startswith("image/")

def main():
    print("=== Ubuntu Image Fetcher (Multi-URL Enhanced) ===")
    print("Mindfully collecting images from the web\n")
    
    urls = input("Enter image URLs (separated by commas): ").split(",")
    urls = [u.strip() for u in urls if u.strip()]
    
    os.makedirs("Fetched_Images", exist_ok=True)
    downloaded_hashes = set()

    for url in urls:
        print(f"\nFetching: {url}")
        try:
            response = requests.get(url, timeout=10, stream=True)
            response.raise_for_status()

            # Check headers
            if not is_image_response(response):
                print("✗ Skipped: URL is not an image.")
                continue
            
            content_length = response.headers.get("Content-Length")
            if content_length and int(content_length) > 10_000_000:  # 10 MB limit
                print("✗ Skipped: Image too large.")
                continue

            content = response.content
            file_hash = get_file_hash(content)
            if file_hash in downloaded_hashes:
                print("✗ Skipped: Duplicate image detected.")
                continue
            downloaded_hashes.add(file_hash)

            # Extract or generate filename
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path) or f"image_{file_hash[:6]}.jpg"
            filepath = os.path.join("Fetched_Images", filename)

            # Prevent overwriting existing files
            if os.path.exists(filepath):
                filename = f"copy_{filename}"
                filepath = os.path.join("Fetched_Images", filename)

            # Save image
            with open(filepath, "wb") as f:
                f.write(content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Network error: {e}")
        except Exception as e:
            print(f"✗ Error: {e}")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
