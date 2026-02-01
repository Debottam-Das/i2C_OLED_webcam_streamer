# Arduino OLED Video Streamer 🎥

A high-performance Python and Arduino integration that streams live video from a PC webcam (or phone via DroidCam) to a 128x64 SSD1306 OLED display.

## 🚀 Features
- **Custom Bit-Packing:** Optimized Python logic to translate OpenCV frames into SSD1306-compatible page bytes.
- **Robust Streaming:** Uses the `requests` library with MJPEG byte-hunting for stable connections to mobile cameras.
- **Adaptive Thresholding:** Real-time image processing to ensure clarity on a 1-bit (black and white) display.
- **Hardware Handshaking:** Serial synchronization to prevent data overflow on the Arduino Uno.

## 🛠️ Hardware Requirements
- **Microcontroller:** Arduino Uno (or compatible).
- **Display:** SSD1306 128x64 I2C OLED.
- **Camera:** Integrated Webcam or DroidCam Mobile App.

## 🔌 Wiring (I2C)
| OLED Pin | Arduino Pin |
| :--- | :--- |
| VCC | 5V |
| GND | GND |
| SDA | A4 |
| SCL | A5 |

## 💻 Setup & Installation

1. **Arduino:**
   - Upload `oled_streamer.ino` to your Uno.
   - Ensure you have the `Wire.h` library installed.

2. **Python:**
   - Install dependencies:
     ```bash
     pip install opencv-python numpy pyserial requests
     ```
   - Update the `SERIAL_PORT` (e.g., 'COM4') and `URL` in the script.
   - Run the script:
     ```bash
     python main.py
     ```

## 🛠️ Project Evolution
This project reached a stable "Checkpoint 1" by optimizing the sensitivity of image thresholding and implementing a "Keep-Alive" HTTP header for the MJPEG stream, preventing connection drops during long sessions.