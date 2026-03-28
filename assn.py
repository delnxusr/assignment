# #•	Write a script that:
# - Reads a video
# - Extracts 10 evenly spaced frames
# - Saves them as images


import cv2 as cv
capture=cv.VideoCapture('cm.mp4')
noframe=int(capture.get(cv.CAP_PROP_FRAME_COUNT))
fr=noframe//10
N=0
while True:
    isTrue,frame=capture.read()
    if cv.waitKey(20) & 0xFF==ord('d'):
        break
    if N%fr==0:
        name='frame'+str(N)+'.jpg'
        cv.imwrite(name,frame)
    if not isTrue:
        break    
    N+=1
capture.release()        


    

