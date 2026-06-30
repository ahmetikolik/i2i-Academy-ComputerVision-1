import cv2
import mediapipe as mp

# MediaPipe el tespiti ve çizim bileşenlerini standart yöntemle başlatıyoruz
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

# El tespiti modelini oluşturuyoruz (Maksimum 1 el algılayacak şekilde)
hands_model = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

# 4 Parmak için uç (Tip) ve alt eklem (PIP) indeksleri (İşaret, Orta, Yüzük, Serçe)
tip_ids = [8, 12, 16, 20]
pip_ids = [6, 10, 14, 18]

# Webcami başlatıyoruz (Varsayılan kamera için 0)
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Kameradan görüntü alınamadı.")
        break

    # Görüntüyü yatayda aynalıyoruz ve MediaPipe için RGB formatına dönüştürüyoruz
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # El tespiti işlemini gerçekleştiriyoruz
    results = hands_model.process(rgb_frame)
    
    total_fingers = 0

    # Eğer ekranda en az bir el tespit edildiyse
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # El eklemlerini ve bağlantı çizgilerini ekrana çiziyoruz
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            landmarks = hand_landmarks.landmark
            fingers = []

            # 1. Başparmak Kontrolü (X ekseninde ucun eklemden daha dışarıda olması)
            if landmarks[4].x > landmarks[3].x:
                fingers.append(1)
            else:
                fingers.append(0)

            # 2. Diğer 4 Parmak Kontrolü (Y ekseninde ucun alt eklemden yukarıda olması)
            for i in range(4):
                if landmarks[tip_ids[i]].y < landmarks[pip_ids[i]].y: # Y değeri yukarı çıktıkça küçülür
                    fingers.append(1)
                else:
                    fingers.append(0)

            # Açık olan parmakları (1 değerlerini) sayıyoruz
            total_fingers = fingers.count(1)

    # Ekrana canlı olarak parmak sayısını yazdırıyoruz
    cv2.putText(frame, f'Parmak Sayisi: {total_fingers}', (40, 80), 
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)

    # Canlı video penceresini gösteriyoruz
    cv2.imshow("i2i Academy - El Takip Projesi", frame)

    # 'q' tuşuna basılırsa döngüden çıkış yapıyoruz
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Kaynakları serbest bırakıp pencereleri kapatıyoruz
cap.release()
cv2.destroyAllWindows()