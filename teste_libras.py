import cv2
import math
from libras.detector_mao import DetectorMao



def calcular_distancia(p1, p2):
    """Calcula a distância usando as propriedades .x e .y do MediaPipe"""
    return math.hypot(p2.x - p1.x, p2.y - p1.y)

def identificar_vogais(pontos):
    """
    Identifica A, E, I, O, U usando os objetos de Landmark.
    pontos[8] é o Indicador, pontos[6] é a articulação abaixo dele.
    """
    # Verificação: No MediaPipe,
    indicador_aberto = pontos[8].y < pontos[6].y
    medio_aberto = pontos[12].y < pontos[10].y
    anelar_aberto = pontos[16].y < pontos[14].y
    minimo_aberto = pontos[20].y < pontos[18].y

    

    # LETRA I: 
    if minimo_aberto and not indicador_aberto and not medio_aberto:
        return "I"

    # LETRA U: 
    if indicador_aberto and medio_aberto and not anelar_aberto:
        return "U"

    # LETRAS COM MÃO FECHADA (A, E, O)
    if not indicador_aberto and not medio_aberto and not anelar_aberto and not minimo_aberto:
        
        dist_o = calcular_distancia(pontos[4], pontos[8])
        
        if dist_o < 0.06: 
            return "O"
        elif pontos[4].y > pontos[6].y: 
            return "E"
        else: 
            return "A"

    return ""



cap = cv2.VideoCapture(0)
detector = DetectorMao()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    
    frame, pontos = detector.detectar(frame)

    letra = ""

    
    if pontos:
        letra = identificar_vogais(pontos)

    cv2.putText(
        frame,
        "Letra: " + letra,
        (50, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        (0, 255, 0),
        3
    )

    cv2.imshow("Detector Libras - Corrigido", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()