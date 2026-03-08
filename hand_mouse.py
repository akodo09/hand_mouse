import cv2
import mediapipe as mp
import pyautogui

cap = cv2.VideoCapture(0)

hand = mp.solutions.hands
hands = hand.Hands()

draw = mp.solutions.drawing_utils

screen_w, screen_h = pyautogui.size()

while True:
    _, frame = cap.read()
    frame = cv2.flip(frame,1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            draw.draw_landmarks(frame, hand_landmarks, hand.HAND_CONNECTIONS)

            for id, lm in enumerate(hand_landmarks.landmark):
                x = int(lm.x * w)
                y = int(lm.y * h)

                if id == 8:
                    screen_x = screen_w / w * x
                    screen_y = screen_h / h * y
                    pyautogui.moveTo(screen_x, screen_y)

                if id == 4:
                    thumb_x = x
                    thumb_y = y

                if id == 8:
                    index_x = x
                    index_y = y

            if abs(index_y - thumb_y) < 20:
                pyautogui.click()

    cv2.imshow("Hand Mouse", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()