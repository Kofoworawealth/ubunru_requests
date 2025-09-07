import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Prompt the user for an image URL
    url = input("Enter the URL of the image you want to fetch: ").strip()

    # Directory to save images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Send a GET request to fetch the image
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Check for HTTP errors

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in the URL, create a default one
        if not filename:
            filename = "downloaded_image.jpg"

        # Path to save the image
        file_path = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(file_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image successfully downloaded and saved as: {file_path}")

    except requests.exceptions.RequestException as e:
        print(f"⚠️ An error occurred while fetching the image: {e}")

if __name__ == "__main__":
    fetch_image()
