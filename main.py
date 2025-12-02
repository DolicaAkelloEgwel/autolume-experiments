import cv2

# from pythonosc.udp_client import SimpleUDPClient

# --------------------------
# OSC SETUP
# --------------------------
# OSC_IP = "127.0.0.1"
# OSC_PORT = 9000
# client = SimpleUDPClient(OSC_IP, OSC_PORT)

# --------------------------
# PERSON DETECTOR (very basic)
# --------------------------
cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "hand.xml"
)

# --------------------------
# CAMERA
# --------------------------
cap = cv2.VideoCapture(0)

# A tuning constant for "distance". Adjust as needed.
REFERENCE_HEIGHT = 150  # pixel height that corresponds to ~1 meter
REFERENCE_DISTANCE = 1.0  # meters

def estimate_distance(h):
    """Very approximate inverse-size distance estimate."""
    if h == 0:
        return None
    return (REFERENCE_HEIGHT / h) * REFERENCE_DISTANCE

# --------------------------
# MAIN LOOP
# --------------------------
while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    bodies = cascade.detectMultiScale(gray, 1.1, 3)

    for (x, y, w, h) in bodies:
        # draw box
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        distance = estimate_distance(h)

        if distance is not None:
            # Send distance over OSC
            # client.send_message("/distance", float(distance))

            # Display value
            cv2.putText(
                frame,
                f"{distance:.2f} m",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2,
            )

    cv2.imshow("Distance Estimation", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
