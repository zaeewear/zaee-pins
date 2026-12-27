"""python3 reel.py gorsel.png cikti.mp4 : 10 sn, tek hafif yakınlaşma, ses kanalı sessiz (müzik Instagram'da audio_id ile eklenir). 10 MB'ı geçerse sona crf ekle, ör. 21"""
import cv2,numpy as np,subprocess,sys,math
im=cv2.imread(sys.argv[1]); h,w=im.shape[:2]; F=300; z1=1.035
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-t','10','-c:v','libx264','-preset','medium','-crf',(sys.argv[3] if len(sys.argv)>3 else '15'),'-maxrate','18M','-bufsize','30M','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','128k','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
cx,cy=.5,.48; b=cv2.GaussianBlur(im,(0,0),.55)
for i in range(F):
    t=i/(F-1); e=.5-.5*math.cos(math.pi*t); z=(1+(z1-1)*e)*1080/w
    M=np.float32([[z,0,1080*cx-z*w*cx],[0,z,1920*cy-z*h*cy]]); p.stdin.write(cv2.warpAffine(b,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).tobytes())
p.stdin.close(); p.wait()
