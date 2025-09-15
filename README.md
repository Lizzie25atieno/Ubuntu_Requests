## Ubuntu Image Fetcher

The Ubuntu Image Fetcher is a simple Python program inspired by the Ubuntu philosophy “I am because we are.” It allows users to download images from the internet and save them neatly in a local folder for later use and sharing.

## About

This tool reflects Ubuntu values:
1. Community: Connects to the global web to fetch shared images.
2. Respect: Handles errors gracefully without crashing.
3. Sharing: Stores all images in one organized place.
4. Practicality: Provides a real-world solution for collecting resources.

## How It Works

1. The program welcomes the user and prompts for one or more image links.
2. It connects to the internet and downloads the images.
3. All downloaded images are stored in a folder called Fetched_Images.
4. If a link is not valid or does not lead to an image, the program skips it without stopping.
5. Duplicate images are detected and avoided, ensuring no clutter.

## Example in Practice

When you run the program, it asks for image links. After entering them, it fetches each image and confirms when saving is complete. The images can then be found in the Fetched_Images folder, ready to be reused or shared.

## Project Structure

1. ubuntu_image_fetcher.py – The main program file.
2. README.md – Documentation of the project.
3. Fetched_Images – The folder where images are saved automatically.

## Ubuntu Philosophy

The project is a small reminder of Ubuntu values:
1. Community is strength.
2. Respect builds connection.
3. Sharing enriches everyone.
