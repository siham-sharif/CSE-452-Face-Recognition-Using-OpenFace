#!/usr/bin/env python -W ignore::DeprecationWarning

# This codes takes an images as an input and shows
# it can identify or how much can it recognizes the person from the model
# triggering the code
# python codes/faster_video_play /Users/test_images/saif_test01.jpg

from imutils.video import FileVideoStream
from imutils.video import FPS
import imutils
import numpy as np
import cv2
import time
from FaceClassifier import FaceClassifier

if __name__ == '__main__':
    # bd cric team
    classifier = FaceClassifier('/Users/FaceRecognition/embeddings/bdCricClassifier.pkl')
    fileVideoStream = FileVideoStream('/Users/test_video/bd_cric_team_singing.mp4').start()

    # CSE facculty
    #classifier = FaceClassifier('/Users/FaceRecognition/embeddings/classifier.pkl')
    #fileVideoStream = FileVideoStream('/Users/test_video/video_saiful_saif.mp4').start()

    time.sleep(1.0)
    fps = FPS().start()

    while fileVideoStream.more():

        # grab the frame from the threaded video file stream, resize
        # it, and convert it to grayscale (while still retaining 3
        # channels)
        frame = fileVideoStream.read()
        frame = imutils.resize(frame, width=450)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        frame = np.dstack([frame, frame, frame])

        reps, bbs = classifier.get_rep(frame, True)

        for idx, bb in enumerate(bbs):
            person, confidence = classifier.predict(reps[idx])
            cv2.rectangle(frame, (bbs[idx].left(), bbs[idx].top()), (bbs[idx].right(), bbs[idx].bottom()),
                          (0, 255, 0), 2)

            if confidence > 0.75:
                cv2.putText(frame, "{} @{:.2f}".format(person.decode('utf-8'), confidence),
                            (bbs[idx].left(), bbs[idx].bottom() + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255),
                            1)

        cv2.imshow('frame', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        fps.update()

    # stop the timer and display FPS information
    fps.stop()
    fileVideoStream.stop()
    cv2.destroyAllWindows()
