import cv2
import mediapipe as mp
import pyautogui
import math

# Setup
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

screen_w, screen_h = pyautogui.size()

def distance(point1, point2):
    return math.hypot(point2[0] - point1[0], point2[1] - point1[1])

cap = cv2.VideoCapture(0)

with mp_hands.Hands(
    model_complexity=0,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
    max_num_hands=1
) as hands:
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            continue

        frame = cv2.flip(frame, 1)  # Mirror
        h, w, _ = frame.shape
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb_frame)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                # Get landmarks
                lm = hand_landmarks.landmark
                index_tip = (int(lm[8].x * w), int(lm[8].y * h))
                thumb_tip = (int(lm[4].x * w), int(lm[4].y * h))
                middle_tip = (int(lm[12].x * w), int(lm[12].y * h))

                # Move mouse with index finger
                screen_x = int(lm[8].x * screen_w)
                screen_y = int(lm[8].y * screen_h)
                pyautogui.moveTo(screen_x, screen_y, duration=0.05)

                # Left click (index + thumb pinch)
                if distance(index_tip, thumb_tip) < 40:
                    cv2.putText(frame, "Left Click", (50, 100),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                    pyautogui.click()

                # Right click (middle + thumb pinch)
                if distance(middle_tip, thumb_tip) < 40:
                    cv2.putText(frame, "Right Click", (50, 150),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
                    pyautogui.click(button='right')

                # Exit gesture (fist = all fingers curled)
                finger_tips = [lm[8].y, lm[12].y, lm[16].y, lm[20].y]
                finger_bases = [lm[6].y, lm[10].y, lm[14].y, lm[18].y]

                if all(tip > base for tip, base in zip(finger_tips, finger_bases)):
                    cv2.putText(frame, "Exit (Fist Detected)", (50, 200),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                    cap.release()
                    cv2.destroyAllWindows()
                    exit()

        cv2.imshow("Virtual Mouse (Press Q to quit)", frame)
        if cv2.waitKey(5) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()
