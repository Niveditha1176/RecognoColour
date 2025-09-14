# RecognoColour
 Real-Time Color & Chemical Indicator Recognizer- RecognoColour

A Python + OpenCV application that uses **live webcam input** to detect the **dominant color at the center of the frame** and display the corresponding **chemical reaction indicator message**.

This project can help visually identify simple chemical indicators in real time—for example, demonstrating how different substances show characteristic colors during lab experiments.

---

##  Features
- **Live webcam color detection**: Tracks the pixel color at the exact center of the video feed.
- **Chemical indicator hints**: Displays an on-screen message suggesting the presence of specific biomolecules or compounds based on hue.
- **Real-time updates**: Instant feedback as the reaction or sample changes color.

---

##  Color → Message Mapping

| Detected Hue | Color Label | Chemical Message |
|--------------|------------|------------------|
| < 5 or ≥ 170 | Red       | More presence of carbohydrates |
| 5 – 9        | Brown     | Confirms proline presence |
| 10 – 21      | Orange    | Indicates presence of carotenoids |
| 22 – 32      | Yellow    | Confirms phosphate presence |
| 33 – 77      | Green     | Less presence of carbohydrates |
| 78 – 130     | Blue      | Confirms DNA presence |
| 131 – 169    | Violet    | Confirms protein presence |

*(Hue measured in HSV color space)*

---

##  Tech Stack
- **Language:** Python 3.x
- **Libraries:**
  - [OpenCV](https://opencv.org/) – webcam capture & color-space processing
  - [NumPy](https://numpy.org/) – (optional, but required by OpenCV)

---

## 📂 File Structure
color-recognition/

├── color recognition.py # Main script for live detection

└── README.md # Project documentation

---

##  How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/Niveditha1176/color-recognition.git
   cd color-recognition
2. **Install dependencies**
   ```bash
   pip install opencv-python
3. **Run the script**
   ```bash
   python "color recognition.py"
    ```
4. Allow webcam access.
   Press Esc to exit.

## How It Works
Captures frames from the webcam and converts them to HSV color space.

Reads the hue at the center pixel of each frame.

Matches the hue range to a predefined chemical indicator message.

Displays both the color name and chemical hint directly on the video feed.

## Screenshots of the outputs 
<img width="1637" height="860" alt="image" src="https://github.com/user-attachments/assets/5d123c6f-476f-45c1-bda8-6987c1d6bbca" />
<img width="1735" height="889" alt="image" src="https://github.com/user-attachments/assets/18093480-ce18-4723-9274-b7925b954e82" />
<img width="1716" height="888" alt="image" src="https://github.com/user-attachments/assets/0feeee16-00e4-4539-bfc4-1d4a881de00e" />
<img width="1774" height="853" alt="image" src="https://github.com/user-attachments/assets/df27153b-d62c-4722-90be-0ab2aca5de1c" />
<img width="1765" height="893" alt="image" src="https://github.com/user-attachments/assets/2b17f7cd-cb7f-4fec-b81d-f3d96ef17f6f" />

## Author
**Niveditha Venkatesh**

**Prompt Engineer & Developer passionate about computer vision and real-time analytics.**

##  License
**This project is released under the MIT License**
 – free to use and modify.
