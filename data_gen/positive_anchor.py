# Importing the libraries
import cv2
import os
import matplotlib.pyplot as plt
import uuid


# Defining folder paths
anchor_path = "data/anchor"
positive_path = "data/positive"

# Establish the connection to camera
cap = cv2.VideoCapture(0)

while cap.isOpened():
    # Read a frame from the camera/webcam
    ret, frame = cap.read()
    # Print the dimensions of the captured frame
    # print(frame.shape)
    # Print the frame (array) to the console
    # print(frame)

    # Crop the frame to a specific region of interest
    frame = frame[120:120 + 250, 200:200 + 250, :]
    # Print the dimensions of the cropped frame
    # print(frame.shape)

    # Collect anchors
    if cv2.waitKey(1) & 0xFF == ord("p"):
        imgname = os.path.join(positive_path, "{}.jpg".format(uuid.uuid1()))
        cv2.imwrite(imgname, frame)
    # Collect positives
    if cv2.waitKey(1) & 0xFF == ord("a"): 
        imgname = os.path.join(anchor_path, "{}.jpg".format(uuid.uuid1()))
        cv2.imwrite(imgname, frame)

    # Validate if the frame was captured successfully
    if not ret:
        print("No frame captured. Exiting...")
        break
    
    # Display the captured frame in a window
    cv2.imshow("Image Collection", frame)

    # Check for the 'q' key press to exit the loop
    # Breaking gracefully if the user presses 'q'
    if cv2.waitKey(1) & 0xFF == ord("q"):
        print("Exiting...")
        break

# Release the camera and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()