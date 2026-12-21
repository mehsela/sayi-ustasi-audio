"""Original procedural synthesis for Sayi Ustasi; no imported samples."""
import numpy as np, wave, subprocess, pathlib, json
ROOT=pathlib.Path(__file__).parent
SR=32000
rng=np.random.default_rng(20261221)
def hz(note): return 440*2**((note-69)/12)
def voice(note,dur,kind='pluck'):
    t=np.arange(round(dur*SR))/SR; f=hz(note)
    if kind=='pad':
        e=np.minimum(t/.23,1)*np.minimum((dur-t)/.38,1)
        s=.55*np.sin(2*np.pi*f*t)+.22*np.sin(2*np.pi*f*1.002*t)+.14*np.sin(4*np.pi*f*t)+.08*np.sin(6*np.pi*f*t)
    elif kind=='bass':
        e=np.minimum(t/.018,1)*np.minimum((dur-t)/.13,1)*np.exp(-t*.65)
        s=.86*np.sin(2*np.pi*f*t)+.14*np.sin(4*np.pi*f*t)
    else:
        e=np.minimum(t/.009,1)*np.minimum((dur-t)/.06,1)*np.exp(-t*(3.2 if kind=='pluck' else 1.8))
        s=.67*np.sin(2*np.pi*f*t)+.17*np.sin(4*np.pi*f*t)+.08*np.sin(2*np.pi*f*3.01*t)+.05*np.sin(2*np.pi*f*4.07*t)*np.exp(-t*7)
    return e*s
def add(buf,start,signal,vol=1,pan=0):
    i=round(start*SR)%len(buf); ix=(np.arange(len(signal))+i)%len(buf)
    buf[ix,0]+=signal*vol*np.sqrt((1-pan)/2)
    buf[ix,1]+=signal*vol*np.sqrt((1+pan)/2)
def save_wav(path,x,sr=SR):
    x=np.asarray(x); pcm=np.int16(np.clip(x,-.999,.999)*32767)
    with wave.open(str(path),'wb') as w:
        w.setnchannels(1 if x.ndim==1 else x.shape[1]);w.setsampwidth(2);w.setframerate(sr);w.writeframes(pcm.tobytes())
def music(name,bpm,chords,melody,timed=False):
    beat=60/bpm; bars=len(chords); n=round(bars*4*beat*SR); buf=np.zeros((n,2))
    for bar,chord in enumerate(chords):
        root=chord[0]; pos=bar*4*beat
        for j,note in enumerate(chord):
            add(buf,pos,voice(note,beat*4.1,'pad'),.052,[-.5,.35,-.15,.6][j%4])
        for j,off in enumerate([0,2] if not timed else [0,1.5,2,3.5]):
            add(buf,pos+off*beat,voice(root-12,beat*(1.35 if not timed else .48),'bass'),.15 if j==0 else .105)
        arp=[chord[1],chord[-1],chord[2],chord[-1],chord[1],chord[2],chord[-1],chord[2]]
        for j,note in enumerate(arp):
            if timed or j in (0,2,3,5,6):
                start=pos+j*.5*beat
                add(buf,start,voice(note+12,beat*.67),.046 if timed else .055,(-1)**j*.35)
        for off,note,length in melody[bar%len(melody)]:
            add(buf,pos+off*beat,voice(note,length*beat,'bell'),.115,.1)
        if timed:
            for j in range(4):
                t=np.arange(round(.12*SR))/SR
                kick=np.sin(2*np.pi*(58*t+4*(1-np.exp(-t*48))))*np.exp(-t*29)*np.minimum(t/.004,1)
                add(buf,pos+j*beat,kick,.09)
                noise=rng.normal(0,1,len(t)); noise=np.diff(noise,prepend=0); noise*=np.exp(-t*82)*np.minimum(t/.003,1)
                add(buf,pos+(j+.5)*beat,noise,.012,(-1)**j*.5)
    # Low-level circular echo preserves the loop's tail at its beginning.
    buf=buf+np.roll(buf,round(.75*beat*SR),axis=0)[:,::-1]*.14+np.roll(buf,round(1.5*beat*SR),axis=0)*.07
    buf-=np.mean(buf,axis=0)
    buf*=.66/max(np.max(np.abs(buf)),1e-8)
    tmp=ROOT/'music'/(name+'.wav'); out=ROOT/'music'/(name+'.mp3')
    save_wav(tmp,buf)
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(tmp),'-c:a','libmp3lame','-b:a','80k',str(out)],check=True)
    tmp.unlink()
    print(name,round(n/SR,2),out.stat().st_size)
# Original note patterns and chord voicings; no external melody or sample.
menu=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,62],[48,55,60,67],[50,57,62,65],[45,52,57,64],[43,50,55,62],
      [48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,62]]
m1=[[(.5,72,1),(2,76,.6),(3,79,.8)],[(0,76,1),(2.5,72,.9)],[(0,69,1.1),(1.5,72,.8),(3,77,.7)],[(1,74,.8),(2.5,71,.6)],[(0,72,1.5),(2.5,79,.8)],[(.5,77,.8),(2,74,1.3)],[(0,76,.75),(1.5,72,1),(3,69,.7)],[(.5,71,.6),(2,74,.9)]]
classic=[[50,57,65,69],[46,53,62,65],[48,55,64,67],[45,52,60,67],[50,57,65,72],[43,50,58,62],[46,53,62,69],[45,52,61,67],
         [50,57,65,69],[46,53,62,65],[48,55,64,67],[45,52,61,67]]
m2=[[(.5,69,1.4),(2.5,72,.7)],[(1,74,1.5)],[(0,76,1),(2,72,.8)],[(.5,69,1),(2.5,67,.8)],[(0,74,1.4),(2,77,1)],[(1,74,1.4)],[(.5,72,1.2),(2.5,69,.8)],[(1,73,1),(3,69,.8)]]
timed=[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59],[45,52,57,64],[41,48,53,60],[50,57,62,65],[43,50,55,62],
       [45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59],[45,52,57,64],[41,48,53,60],[50,57,62,65],[43,50,55,59]]
m3=[[(0,72,.65),(1,76,.55),(2.5,79,.9)],[(.5,77,.7),(2,72,.6),(3,69,.7)],[(0,76,.6),(1.5,79,.7),(3,84,.8)],[(0,83,.8),(2,74,.6),(3,71,.6)],[(0,76,.65),(1,72,.7),(2.5,81,.9)],[(.5,77,.7),(2,76,.6),(3,72,.7)],[(0,74,.6),(1.5,77,.7),(3,81,.8)],[(0,79,.8),(2,74,.7),(3,71,.6)]]
music('menu_music',96,menu,m1)
music('classic_music',72,classic,m2)
music('timed_music',120,timed,m3,True)

def effect(name,notes,spacing=.07,dur=.14,vol=.6):
    end=(len(notes)-1)*spacing+dur+.04; buf=np.zeros(round(end*SR))
    for i,n in enumerate(notes):
        v=voice(n,dur); j=round(i*spacing*SR); buf[j:j+len(v)]+=v
    buf*=vol/max(np.max(np.abs(buf)),1e-8)
    save_wav(ROOT/'effects'/(name+'.wav'),buf)
effect('merge',[72,79],.055,.16,.62)
effect('move',[57],.04,.09,.30)
effect('undo',[74,69,64],.045,.12,.47)
effect('joker',[67,72,76,81],.055,.22,.60)
effect('reward',[72,76,79,84],.075,.24,.61)
effect('gift',[72,79,76,84,88],.085,.26,.62)
effect('record',[60,67,72,76,79,84],.10,.35,.65)
effect('game_over',[69,65,62,57],.12,.29,.51)
effect('click',[76],.025,.055,.25)
effect('countdown',[82],.04,.13,.43)
effect('level_up',[60,64,67,72,76,84],.085,.27,.62)
effect('rescue',[60,67,74,79],.07,.23,.58)
effect('time_bonus',[69,76,81],.06,.18,.57)
effect('delete',[72,60],.045,.12,.39)
effect('achievement',[65,69,72,77,81],.08,.27,.62)
