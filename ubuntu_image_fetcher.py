import requests
import os
from urllib.parse import urlparse
import hashlib

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL(s) from user (single or multiple)
    urls = input("Please enter the image URL(s), separated by spaces: ").split()
    
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    # Keep track of hashes to prevent duplicates
    seen_hashes = set()

    for url in urls:
        try:
            # Fetch the image with headers for safety
            headers = {"User-Agent": "UbuntuFetcher/1.0"}
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()  # Raises for 4xx/5xx

            # Check if content is actually an image
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipped (not an image): {url}")
                continue

            # Generate filename
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
            
            filepath = os.path.join("Fetched_Images", filename)

            # Check for duplicates by hashing content
            file_hash = hashlib.md5(response.content).hexdigest()
            if file_hash in seen_hashes:
                print(f"✗ Duplicate skipped: {filename}")
                continue
            seen_hashes.add(file_hash)

            # Save image
            with open(filepath, "wb") as f:
                f.write(response.content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred: {e}")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
