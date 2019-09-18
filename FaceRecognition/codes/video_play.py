#!/usr/bin/env python -W ignore::DeprecationWarning

# This codes takes an images as an input and shows
# it can identify or how much can it recognizes the person from the model
# triggering the code
# python -W ignore codes/video_play.py

from imutils.video import FileVideoStream
from imutils.video import FPS
import imutils
import numpy as np
import cv2
import time
from FaceClassifier import FaceClassifier

if __name__ == '__main__':
    #bd cric team
    #classifier = FaceClassifier('/Users/FaceRecognition/embeddings/bdCricClassifier.pkl')
    #fileVideoStream = FileVideoStream('/Users/test_video/bd_cric_team_singing.mp4').start()
    # CSE facculty
    classifier = FaceClassifier('/Users/FaceRecognition/embeddings/classifier.pkl')
    #fileVideoStream = FileVideoStream('/Users/test_video/mzi_fb_page_opening.mp4').start()
    fileVideoStream = FileVideoStream('/Users/test_video/video_saiful_saif.mp4').start()


    time.sleep(1.0)
    fps = FPS().start()
    counter = 0
    temp_bb = None
    temp_name = None

    while fileVideoStream.more():

        # grab the frame from the threaded video file stream, resize
        # it, and convert it to grayscale (while still retaining 3
        # channels)
        frame = fileVideoStream.read()
        frame = imutils.resize(frame, width=450)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        frame = np.dstack([frame, frame, frame])

        if counter >= 15:
            reps, boundingBoxes = classifier.get_rep(frame, True)

            for indexInArray, boundingBox in enumerate(boundingBoxes):
                person, confidence = classifier.predict(reps[indexInArray])
                cv2.rectangle(frame, (boundingBoxes[indexInArray].left(), boundingBoxes[indexInArray].top()), (boundingBoxes[indexInArray].right(), boundingBoxes[indexInArray].bottom()),
                              (0, 255, 0), 2)

                if confidence > 0.70:
                    temp_bb = boundingBoxes[indexInArray]
                    temp_name = "{} @{:.2f}".format(person.decode('utf-8'), confidence)
                    cv2.putText(frame, "{} @{:.2f}".format(person.decode('utf-8'), confidence),
                                (boundingBoxes[indexInArray].left(), boundingBoxes[indexInArray].bottom() + 20), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 255, 0),
                                1)
            counter = 0
        else:
            if not (temp_bb is None):
                boundingBox = temp_bb
                cv2.rectangle(frame, (boundingBox.left(), boundingBox.top()), (boundingBox.right(), boundingBox.bottom()), (0, 255, 0), 2)
                cv2.putText(frame, temp_name,
                            (boundingBox.left(), boundingBox.bottom() + 20), cv2.FONT_HERSHEY_TRIPLEX, 0.5, (0, 255, 0),
                            1)

            counter += 1

        cv2.imshow('frame', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        fps.update()

    # stop the timer and display FPS information
    fps.stop()
    fileVideoStream.stop()
    cv2.destroyAllWindows()
