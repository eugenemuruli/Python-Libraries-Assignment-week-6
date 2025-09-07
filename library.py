"""
Ubuntu-Inspired Image Fetcher
Philosophy: "I am because we are" — Ubuntu

This tool respectfully connects to the global web community,
fetches shared images, and organizes them mindfully for later appreciation.
Handles errors with grace, validates content, and avoids duplicates.

Author: Eugene (Assignment Completed)
"""

import requests
import os
import hashlib
from urllib.parse import urlparse
from pathlib import Path

# Directory to save images
IMAGE_DIR = "Fetched_Images"

def generate_filename_from_url(url):
    """Extract filename from URL or generate a default one."""
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)
    if not filename or '.' not in filename:
        # Fallback: use last segment of path or default
        path_segments = parsed.path.strip('/').split('/')
        if path_segments:
            filename = path_segments[-1] or "downloaded_image"
        else:
            filename = "downloaded_image"
        # Add extension if missing
        if '.' not in filename:
            filename += ".jpg"
    return filename

def compute_file_hash(content):
    """Compute SHA-256 hash of image content to detect duplicates."""
    return hashlib.sha256(content).hexdigest()

def is_duplicate(content, directory):
    """Check if an image with identical content already exists."""
    hash_new = compute_file_hash(content)
    for file in Path(directory).iterdir():
        if file.is_file():
            with open(file, 'rb') as f:
                if compute_file_hash(f.read()) == hash_new:
                    return True, file.name
    return False, None

def validate_content_type(response):
    """Ensure the response is an image by checking Content-Type header."""
    content_type = response.headers.get('Content-Type', '')
    if not content_type.startswith('image/'):
        raise ValueError(f"URL does not point to an image. Content-Type: {content_type}")
    return content_type

def fetch_and_save_image(url):
    """Fetch a single image from URL and save it to Fetched_Images."""
    try:
        print(f"\n📡 Attempting to fetch: {url}")
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad responses

        # Validate content type for safety
        validate_content_type(response)

        # Generate filename
        filename = generate_filename_from_url(url)
        filepath = os.path.join(IMAGE_DIR, filename)

        # Check for duplicates
        is_dup, existing_file = is_duplicate(response.content, IMAGE_DIR)
        if is_dup:
            print(f"⚠️  Duplicate detected! Already saved as: {existing_file}")
            return

        # Save image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.Timeout:
        print("✗ Request timed out. The server is taking too long to respond.")
    except requests.exceptions.ConnectionError:
        print("✗ Connection error. Please check your internet or the URL.")
    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP Error: {e}")
    except ValueError as e:
        print(f"✗ Validation Error: {e}")
    except PermissionError:
        print("✗ Permission denied: Cannot write to directory.")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Create directory if it doesn't exist
    os.makedirs(IMAGE_DIR, exist_ok=True)

    urls_input = input("Please enter image URL(s) separated by commas (or press Enter for single): ").strip()

    if not urls_input:
        print("No URL provided. Exiting.")
        return

    # Split URLs if multiple provided
    urls = [url.strip() for url in urls_input.split(',') if url.strip()]

    for url in urls:
        fetch_and_save_image(url)

    print("\n🌍 Connection strengthened. Community enriched.")
    print("Thank you for practicing mindful downloading.")

if __name__ == "__main__":
    main()