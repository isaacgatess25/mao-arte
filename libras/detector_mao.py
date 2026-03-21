import mediapipe as mp
import cv2

class DetectorMao:

    def __init__(self):

        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(max_num_hands=1)

        self.mp_draw = mp.solutions.drawing_utils

    def detectar(self, frame):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        resultado = self.hands.process(rgb)

        pontos = None

        if resultado.multi_hand_landmarks:

            for hand_landmarks in resultado.multi_hand_landmarks:

                self.mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS
                )

                pontos = hand_landmarks.landmark

        return frame, pontos