# CSE-452-Face-Recognition-Using-OpenFace

Dockerfile (docker ps -a)

added env variable
installed new modules :
    vim \
    gedit \
    x11-apps \
    x11-xserver-utils \
    libcanberra-gtk-module \
    libcanberra-gtk3-module \
    packagekit-gtk3-module \

[ mac ]

In one terminal : socat TCP-LISTEN:6000,reuseaddr,fork UNIX-CLIENT:\"$DISPLAY\"

In second terminal : open -a Xquartz

On the same 2nd terminal : 
docker run -e DISPLAY=192.168.0.103:0 -v /Users/sihamsharif/thesis:/Users -p 9000:9000 -p 8000:8000 -t -i bamos/openface /bin/bash

cd /Users/FaceRecognition/
python codes/predictor.py cricketers-test-image/Mahmudullah.jpg

[ linux ]
 
docker run -e DISPLAY=192.168.0.103:0 -v /home/sihamsharif/thesis:/Users -p 9000:9000 -p 8000:8000 -t -i bamos/openface /bin/bash
docker run -v /tmp/.X11-unix/:/tmp/.X11-unix/:ro -v /home/sihamsharif/thesis:/Users -p 9000:9000 -p 8000:8000 -t -i bamos/openface /bin/bash
 
From Pycharm project
 
Step 1 → Detecting Pose and Alignment of Eyes from Images
 
under FaceRecog folder
> mkdir aligned-cse-dept-faculty
 
From openface folder
> ./util/align-dlib.py ../FaceRecognition/training-images/ align outerEyesAndNose ../FaceRecognition/aligned-cse-dept-faculty/ --size 96
 
Step 2 → Creating Embedding (Creating vector array for aligned images)
 
from openface folder [creating labels]
 
> ./batch-represent/main.lua -outDir ../FaceRecognition/embeddings/ -data ../FaceRecognition/aligend-combined-faces/
 
Step 3 → [labels to model ] training my data to create a model
 
from openface
> ./demos/classifier.py train ../FaceRecognition/embeddings/
 
Step 4 → Recognizing face from Images
 
from openface folder
command line confidence check : .
 
> ./demos/classifier.py infer ../FaceRecognition/embeddings/classifier.pkl /Users/test_images/Mahmudullah.jpg
 
showing via XQuartz
 
> cd /Users/FaceRecognition/
> python codes/predictor.py /Users/test_images/saif_test01.jpg
 
Video search faster
 
 
 
 
[removing all docker container]
 
docker stop $(docker ps -a -q)
docker rm $(docker ps -a -q)
 
[EXTRA]
 
[creating a red rectangle image over a photo]
 
root@444e366f56f1:/Users/FaceRecognition# pwd
/Users/FaceRecognition
root@444e366f56f1:/Users/FaceRecognition# python codes/finding_face_yellow_rectangle.py mzi_orig_01.jpg 
 
https://gist.github.com/ageitgey/1c1cb1c60ace321868f7410d48c228e1
 
 
[finding landmark position on face]
 
root@444e366f56f1:/Users/FaceRecognition/codes# pwd
/Users/FaceRecognition/codes
root@444e366f56f1:/Users/FaceRecognition/codes# python finding_landmark_68_points.py ../mzi_orig_01.jpg 
 
copy shape.dat file to codes and run the .py file from codes folder
 
code for finding landmark -- https://gist.github.com/ageitgey/ae340db3e493530d5e1f9c15292e5c74

[projecting face]

https://gist.github.com/ageitgey/82d0ea0fdb56dc93cb9b716e7ceb364b
 
root@444e366f56f1:/Users/FaceRecognition/codes# python projecting_faces.py ../mzi_blackAndWhite_02.jpg
Found 1 faces in the image file ../mzi_blackAndWhite_02.jpg
- Face #0 found at Left: 44 Top: 62 Right: 199 Bottom: 216
 
[image turned to array matrix images]
code -- https://github.com/cmusatyalab/openface/blob/master/batch-represent/batch-represent.lua
https://gist.github.com/ageitgey/ddbae3b209b6344a458fa41a3cf75719
 
