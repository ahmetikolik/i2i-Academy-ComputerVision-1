# Real-Time Finger Counting Application using Computer Vision

[cite_start]This project is developed as part of the i2i Academy training program. [cite_start]It demonstrates a real-time computer vision application that detects a human hand through a webcam feed and dynamically counts the number of fingers held up[cite: 48].

## Project Objective
[cite_start]The main goal of this project is to combine theoretical Computer Vision (CV) concepts with practical application using Python [cite: 47][cite_start], utilizing pre-trained frameworks for real-time hand landmark tracking[cite: 48, 56].

## Features
* [cite_start]**Real-Time Tracking:** Captures live webcam feed frame-by-frame using OpenCV[cite: 55].
* [cite_start]**Hand Landmark Extraction:** Uses MediaPipe Hands to detect and map 21 specific hand joints/landmarks in real-time[cite: 56].
* [cite_start]**Algorithmic Logic:** Implements custom coordinate comparison to evaluate whether each finger is open or closed[cite: 57].
* [cite_start]**Live HUD Overlay:** Displays the final finger count dynamically as live text directly on the video window[cite: 58].

## Algorithmic Logic
* **4 Fingers (Index, Middle, Ring, Pinky):** The system compares the $Y$-coordinate of each fingertip against its corresponding lower joint. If the tip is higher on the screen (lower $Y$ value), it is classified as **open**.
* **Thumb:** Tracked horizontally along the $X$-axis since it moves sideways rather than vertically.

## Prerequisites & Installation

Make sure you have Python installed, then install the required dependencies:

```bash
pip install opencv-python mediapipe
