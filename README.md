# ASCII Video Art

Plays a video file or webcam feed as live ASCII art, using Python, OpenCV and NumPy.

## Features
- Works with video files or a webcam
- Keeps the aspect ratio
- Boosts contrast with histogram equalization
- Pre-draws characters for faster rendering

## Requirements
Python 3.9 or newer

## Setup
```
pip install -r requirements.txt
```

## Usage
```
python ascii_video.py myvideo.mp4
python ascii_video.py
```
The second command uses the webcam. Press Q or ESC to quit.

## How it works
Each frame is converted to grayscale, shrunk to a character grid, and each pixel's brightness is mapped to a character.
