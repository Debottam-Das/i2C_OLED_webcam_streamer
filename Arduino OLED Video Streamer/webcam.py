import cv2
import serial
import time
import numpy as np

# --- CONFIG ---
PORT = 'COM4'
BAUD_RATE = 115200


def pack_bits_for_oled(thresh_img):
    """
    Manually packs bits into the SSD1306 Page format:
    8 horizontal pages, each 8 pixels high.
    """
    # Ensure image is exactly 128x64
    h, w = thresh_img.shape
    buffer = bytearray(1024)

    # Process each 'Page' (8 rows at a time)
    for page in range(8):
        for x in range(128):
            byte = 0
            for bit in range(8):
                y = page * 8 + bit
                # If pixel is white (255), set the bit
                if thresh_img[y, x] > 0:
                    byte |= (1 << bit)
            buffer[page * 128 + x] = byte
    return buffer


try:
    ser = serial.Serial(PORT, BAUD_RATE, timeout=0.1)
    time.sleep(2)
    ser.reset_input_buffer()
except Exception as e:
    print(f"Connection Error: {e}");
    exit()

cap = cv2.VideoCapture(0)
ready = True

def nothing(x): pass

cv2.namedWindow('Tuning')
# Block size must be odd and > 1. We'll convert the slider value (0-50) to (3-101)
cv2.createTrackbar('BlockSize', 'Tuning', 5, 50, nothing)#16night
cv2.createTrackbar('Constant_C', 'Tuning', 2, 25, nothing)#2night

while cap.isOpened():
    ret, frame = cap.read()
    ret, frame = cap.read()
    if ret:
        # 1 = Horizontal flip (Mirror)
        # 0 = Vertical flip
        # -1 = Both
        frame = cv2.flip(frame, 1)
    if not ret: break

    # Processing
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, (128, 64))
    # 11 is the neighborhood size, 2 is the constant subtracted from the mean
    # 1. Get values from sliders
    b_val = cv2.getTrackbarPos('BlockSize', 'Tuning')
    blockSize = (b_val * 2) + 3  # Ensures it is always odd and at least 3
    C = cv2.getTrackbarPos('Constant_C', 'Tuning')

    # 2. Apply Adaptive Threshold
    thresh = cv2.adaptiveThreshold(resized, 255,
                                   cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY,
                                   blockSize, C)

    cv2.imshow('PC Preview', thresh)

    # Handshake check
    if ser.in_waiting > 0:
        if b'R' in ser.read(ser.in_waiting):
            ready = True

    if ready:
        # USE THE CUSTOM PACKER
        data = pack_bits_for_oled(thresh)
        ser.write(b'S' + data)
        ser.flush()
        ready = False

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
ser.close()