import subprocess, os
F='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; FB='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
W,H,FPS=1080,1920,30
# (src, dur, [(start,end,text)], zoom dir, extra question cards)
def cap(t0,t1,txt,y=1480,size=56,font=F):
    fn=f'txt{abs(hash((t0,t1,txt)))}.txt'; open(fn,'w').write(txt)
    return f"drawtext=fontfile={font}:textfile={fn}:fontsize={size}:fontcolor=white:line_spacing=10:box=1:boxcolor=0x2b1a1e@0.78:boxborderw=22:x=(w-text_w)/2:y={y}:enable='between(t,{t0},{t1})'"
def card(t0,txt,y,label=None):
    fn=f'card{abs(hash((t0,txt)))}.txt'; open(fn,'w').write(txt)
    s=f"drawtext=fontfile={F}:textfile={fn}:fontsize=40:fontcolor=0x2b1a1e:box=1:boxcolor=white@0.96:boxborderw=24:x=80:y={y}:enable='gte(t,{t0})'"
    if label:
        fl=f'lab{abs(hash((t0,txt)))}.txt'; open(fl,'w').write(label)
        s=f"drawtext=fontfile={F}:textfile={fl}:fontsize=28:fontcolor=0x2b1a1e@0.7:x=80:y={y-44}:enable='gte(t,{t0})',"+s
    return s
segs=[
 ('collar',3.4,[cap(0.2,3.4,'why a calming collar?')],'in',[]),
 ('window',4.2,[cap(0.0,4.2,'Questions we get',y=1620,size=40)],'out',[card(0.2,'Does it actually work?',420),card(1.5,'Is it just another plug-in?',540),card(3.1,'Why not a spray?',660)]),
 ('tin',4.85,[cap(0.0,1.58,"here's the honest answer"),cap(1.58,4.85,"coming soon")],'in',[]),
 ('wearing',6.91,[cap(0.3,6.91,'inspired by natural\nfeline signals')],'pan',[]),
 ('collar',7.98,[cap(0.0,7.98,'F3 feline pheromone\ntechnology')],'in',[]),
 ('rest',6.7,[cap(0.0,4.3,'portable by design'),cap(4.3,6.7,'no plug-in required')],'in',[]),
 ('fitting',2.2,[cap(0.0,2.2,'a slide buckle')],'in',[]),
 ('fitcheck',2.0,[cap(0.0,2.0,'two fingers of room')],'in',[]),
 ('trim',1.2,[cap(0.0,1.2,'trim the rest')],'in',[]),
 ('window',7.6,[cap(0.0,1.8,'every cat responds differently'),cap(1.8,4.4,'some show no change'),cap(4.4,7.6,'sudden change? vet first')],'in2',[]),
 ('pack',3.62,[cap(0.0,3.62,'coming soon\njoin the waitlist')],'out',[]),
]
clips=[]
for i,(src,dur,caps,mode,cards) in enumerate(segs):
    n=int(dur*FPS)
    if mode=='in': z=f"zoompan=z='min(1+0.03*on/{n}*4,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS}"
    elif mode=='in2': z=f"zoompan=z='1.35+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih*0.62-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS}"
    elif mode=='out': z=f"zoompan=z='1.12-0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS}"
    else: z=f"zoompan=z='1.15':x='(iw-iw/zoom)*on/{n}':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS}"
    vf=','.join([f'scale={W*2}:{H*2}',z]+cards+caps+[f'fade=t=in:st=0:d=0.25,fade=t=out:st={dur-0.25}:d=0.25'])
    out=f'seg{i:02d}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',f'src-{src}.png','-vf',vf,'-t',str(dur),'-r',str(FPS),'-pix_fmt','yuv420p','-c:v','libx264','-preset','fast','-crf','18',out],check=True)
    clips.append(out)
# end card
open('end1.txt','w').write('Get first access'); open('end2.txt','w').write('urpick.shop'); open('end3.txt','w').write('Coming soon. Join the waitlist and hear first.'); open('end4.txt','w').write('Thoughtfully picked for your cat')
vf=(f"[0:v]scale={W}:{H}[bg];[1:v]scale=520:-1[m];[bg][m]overlay=(W-w)/2:560,"
    f"drawtext=fontfile={FB}:textfile=end1.txt:fontsize=76:fontcolor=0x2b1a1e:x=(w-text_w)/2:y=1040,"
    f"drawtext=fontfile={FB}:textfile=end2.txt:fontsize=64:fontcolor=0xb5692b:x=(w-text_w)/2:y=1150,"
    f"drawtext=fontfile={F}:textfile=end3.txt:fontsize=34:fontcolor=0x2b1a1e@0.75:x=(w-text_w)/2:y=1260,"
    f"drawtext=fontfile={F}:textfile=end4.txt:fontsize=30:fontcolor=0xb5692b:x=(w-text_w)/2:y=1340,fade=t=in:st=0:d=0.3,fade=t=out:st=3.2:d=0.5")
subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=c=0xfff8f1:s={W}x{H}:r={FPS}','-loop','1','-i','mono.png','-filter_complex',vf,'-t','3.7','-pix_fmt','yuv420p','-c:v','libx264','-preset','fast','-crf','18','seg99.mp4'],check=True)
clips.append('seg99.mp4')
open('list.txt','w').write(''.join(f"file '{c}'\n" for c in clips))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','urpick-calm-collar-ad6-v5-silent.mp4'],check=True)
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','urpick-calm-collar-ad6-v5-silent.mp4'],capture_output=True,text=True).stdout)
