import cv2

# Establish the connection to camera
cap = cv2.VideoCapture(0)
while cap.isOpened():
    ret, frame =cap.read()

    cv2.imshow("Image Collection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()