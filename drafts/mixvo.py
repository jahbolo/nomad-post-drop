# Place each line of one voice take on its cue (voice only, no bed), two-pass loudness to -14 LUFS.
# usage: python3 mixvo.py <topic> ; reads <topic>/v3/vo-take1.mp3 and <topic>/v3/<topic>-novoice-v3.mp4
import subprocess, json, sys
topic=sys.argv[1]
P={'lifespan-upkeep':dict(dur=34.6,lines=[(0,3.92,0.2,1),(4.0,9.56,4.2,1),(9.76,14.8,9.9,1.06),(14.92,19.92,14.6,1.06),(20.0,23.84,19.6,1.06),(24.0,29.28,23.6,1.05),(29.4,31.84,29.0,1),(32.0,34.16,31.9,1)]),
   'power-at-once':dict(dur=35.0,lines=[(0,3.2,0.3,1),(3.44,7.36,3.8,1),(7.6,14.2,7.9,1),(14.4,17.28,14.6,1),(17.52,23.0,17.6,1),(23.28,27.88,23.5,1),(28.16,31.2,29.2,1),(31.44,33.68,32.4,1)]),
   'off-grid-vs-hybrid':dict(dur=35.2,lines=[(0,2.48,0.2,1),(2.96,7.04,3.4,1),(7.28,11.4,8.6,1),(11.6,16.4,13.4,1),(16.64,20.0,19.6,1),(20.04,23.76,23.1,1),(23.88,26.48,27.2,1),(26.6,28.96,30.0,1),(29.16,31.28,32.6,1)])}[topic]
d=f'{topic}/v3'; prev=-1; f=[]
# snap each cut to the real pauses in the take (word timings run late, which clipped first syllables)
import re as _re
r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{d}/vo-take1.mp3','-af','silencedetect=noise=-38dB:d=0.1','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in _re.findall(r'silence_start: ([0-9.]+)',r)]; en=[float(x) for x in _re.findall(r'silence_end: ([0-9.]+)',r)]
sil=[]
for a_,b_ in zip(st,en):
    if sil and a_-sil[-1][1]<0.05: sil[-1][1]=b_
    else: sil.append([a_,b_])
TOT=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{d}/vo-take1.mp3'],capture_output=True,text=True).stdout)
NL=len(P['lines'])
for i,(a,b,c,k) in enumerate(P['lines']):
    if i>0:
        s0,e0=min(sil,key=lambda z:abs(z[1]-a)); a=max(s0,e0-0.05)
    else: a=0
    if i<NL-1:
        s0,e0=min(sil,key=lambda z:abs(z[0]-b)); b=min(e0,s0+0.08)
    else: b=TOT
    print(f'  cut {a:6.2f}-{b:6.2f}')
    t=max(c,prev+0.12); L=(b-a)/k; prev=t+L
    print(f'line {i+1}: {t:6.2f} -> {prev:6.2f}')
    f.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,atempo={k},afade=t=in:d=0.02,afade=t=out:st={L-0.04:.3f}:d=0.04,aresample=48000,aformat=channel_layouts=stereo,adelay={int(t*1000)}|{int(t*1000)}[v{i}]")
assert prev<=P['dur']-0.2, prev
n=len(P['lines'])
f.append("".join(f"[v{i}]" for i in range(n))+f"amix=inputs={n}:normalize=0,apad=whole_dur={P['dur']},atrim=0:{P['dur']},LOUDNORM[out]")
base=";\n".join(f)
open(f'{d}/filter.txt','w').write(base.replace('LOUDNORM','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json'))
r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{d}/vo-take1.mp3','-filter_complex_script',f'{d}/filter.txt','-map','[out]','-f','null','-'],capture_output=True,text=True).stderr
m=json.loads(r[r.rindex('{'):r.rindex('}')+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
open(f'{d}/filter.txt','w').write(base.replace('LOUDNORM',ln))
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-i',f'{d}/vo-take1.mp3','-filter_complex_script',f'{d}/filter.txt','-map','[out]','-ar','48000','-c:a','pcm_s16le',f'{d}/mix-v3.wav'],check=True)
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-i',f'{d}/{topic}-novoice-v3.mp4','-i',f'{d}/mix-v3.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',f'{d}/{topic}-voiced-v3.mp4'],check=True)
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-i',f'{d}/{topic}-voiced-v3.mp4','-vf','scale=720:1280,fps=30','-c:v','libx264','-preset','veryfast','-b:v','650k','-maxrate','750k','-bufsize','1500k','-c:a','aac','-b:a','96k','-movflags','+faststart',f'{d}/{topic}-voiced-v3-tiktok.mp4'],check=True)
r=subprocess.run(['ffmpeg','-hide_banner','-i',f'{d}/{topic}-voiced-v3.mp4','-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr
m=json.loads(r[r.rindex('{'):r.rindex('}')+1]); print('final LUFS',m['input_i'],'TP',m['input_tp'])
