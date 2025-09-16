# ubuntu_image_fetcher.py
"""
Ubuntu Image Fetcher
--------------------
"I am because we are" - Ubuntu Philosophy

This script connects to the global community of the internet,
respectfully fetches shared image resources, and organizes them
for later appreciation.
"""

import os
import requests
from urllib.parse import urlparse

def fetch_image(url: str) -> None:
    """Fetch an image from the given URL and save it locally."""
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises an error for bad HTTP status codes

        # Check content type to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ The provided URL does not point to an image (got {content_type}).")
            return

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:  
            filename = "downloaded_image.jpg"

        # Save the image in binary mode
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, "wb") as file:
            file.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.\n")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask for user input
    url = input("Please enter the image URL: ").strip()
    fetch_image(url)


if __name__ == "__main__":
    main()