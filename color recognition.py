import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not access the webcam.")
    exit()

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Error: Failed to capture frame from webcam.")
        break

    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    height, width, _ = frame.shape

    cx = int(width / 2)
    cy = int(height / 2)

    # Picker for pixel value
    pixel_center = hsv_frame[cy, cx]
    hue_value = pixel_center[0]
    color = "undefined"
    message = ""

    if hue_value < 5:
        color = "Red"
        message = "More presence of carbohydrates"
    elif hue_value < 10:
        color = "Brown"
        message = "Confirms proline presence"
    elif hue_value < 22:
        color = "Orange"
        message = "Indicates presence of carotenoids"
    elif hue_value < 33:
        color = "Yellow"
        message = "Confirms phosphate presence"
    elif hue_value < 78:
        color = "Green"
        message = "Less presence of carbohydrates"
    elif hue_value < 131:
        color = "Blue"
        message = "Confirms DNA presence"
    elif hue_value < 170:
        color = "Violet"
        message = "Confirms protein presence"
    else:
        color = "Red"
        message = "More presence of carbohydrates"

    pixel_center_bgr = frame[cy, cx]
    b, g, r = int(pixel_center_bgr[0]), int(pixel_center_bgr[1]), int(pixel_center_bgr[2])

    # Display the color and message on the frame
    cv2.putText(frame, color, (10, 70), 0, 1.5, (b, g, r), 2)
    cv2.putText(frame, message, (10, 110), 0, 1, (b, g, r), 2)  # Message in the same color
    cv2.circle(frame, (cx, cy), 5, (25, 25, 25), 3)

    cv2.imshow("frame", frame)
    key = cv2.waitKey(1)
    if key == 27:  # Press 'Esc' to exit
        break

cap.release()
cv2.destroyAllWindows()



