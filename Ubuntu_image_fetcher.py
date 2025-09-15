import requests
import os
from urllib.parse import urlparse
import hashlib

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Ask user for one or more URLs
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()
    
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)
    
    for url in urls:
        try:
            # Fetch the image
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raise exception for HTTP errors
            
            # Check for important headers (basic precaution)
            content_type = response.headers.get("Content-Type", "")
            if "image" not in content_type:
                print(f"✗ Skipped: {url} (Not an image)")
                continue
            
            # Extract filename from URL
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            
            # If no filename, generate one
            if not filename:
                filename = "downloaded_image.jpg"
            
            # Avoid duplicate downloads using file hash
            file_hash = hashlib.md5(response.content).hexdigest()
            filepath = os.path.join("Fetched_Images", filename)
            
            if os.path.exists(filepath):
                # Compare existing file hash
                with open(filepath, "rb") as f:
                    existing_hash = hashlib.md5(f.read()).hexdigest()
                if file_hash == existing_hash:
                    print(f"✓ Duplicate skipped: {filename}")
                    continue
                else:
                    # Append hash part to filename if different file with same name
                    filename = f"{os.path.splitext(filename)[0]}_{file_hash[:6]}.jpg"
                    filepath = os.path.join("Fetched_Images", filename)
            
            # Save the image
            with open(filepath, "wb") as f:
                f.write(response.content)
            
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url}: {e}")
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
