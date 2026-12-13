# AC on solar v4: place each voice line of take 1 on its cue, mix over the v3 sfx bed.
import subprocess, json
segs=[(0.00,3.72),(4.20,7.39),(7.87,12.27),(12.63,17.42),(17.82,19.83),(20.26,24.37),(24.83,29.51),(29.92,31.97),(32.41,34.41)]
cues=[0.3,4.0,8.2,12.8,17.4,21.0,24.9,30.2,32.5]
tempo=[1,1,1,1.08,1,1,1,1,1]
gaps=[0.18,0.18,0.18,0.10,0.18,0.18,0.18,0.18,0.18]
pad=0.04; gap=0.18; prev=-1; place=[]
for (a,b),c,k,g in zip(segs,cues,tempo,gaps):
    a=max(0,a-pad); b=min(34.56,b+pad); t=max(c,prev+g); place.append((a,b,t,k)); prev=t+(b-a)/k
assert prev<=34.75, prev
f=[]
for i,(a,b,t,k) in enumerate(place):
    L=(b-a)/k
    f.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,atempo={k},afade=t=in:d=0.02,afade=t=out:st={L-0.03:.3f}:d=0.03,aresample=48000,aformat=channel_layouts=stereo,adelay={int(t*1000)}|{int(t*1000)}[v{i}]")
f.append("".join(f"[v{i}]" for i in range(len(place)))+f"amix=inputs={len(place)}:normalize=0,apad=whole_dur=35,atrim=0:35,asplit=2[vo][sc]")
f.append("[1:a]volume=-4dB[bed]")
f.append("[bed][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=300[ducked]")
f.append("[vo][ducked]amix=inputs=2:normalize=0,LOUDNORM[out]")
base=";\n".join(f)
open("filter.txt","w").write(base.replace("LOUDNORM","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json"))
r=subprocess.run(["ffmpeg","-hide_banner","-i","../v4/vo-take1.mp3","-i","../v3/sfx-v3.wav","-filter_complex_script","filter.txt","-map","[out]","-f","null","-"],capture_output=True,text=True).stderr
m=json.loads(r[r.rindex("{"):r.rindex("}")+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
open("filter.txt","w").write(base.replace("LOUDNORM",ln))
for a,b,t,k in place: print(f"{t:6.2f} -> {t+(b-a)/k:6.2f}  (take {a:.2f}-{b:.2f}, x{k})")
subprocess.run(["ffmpeg","-y","-hide_banner","-loglevel","error","-i","../v4/vo-take1.mp3","-i","../v3/sfx-v3.wav","-filter_complex_script","filter.txt","-map","[out]","-ar","48000","-c:a","pcm_s16le","mix-v5.wav"],check=True)
subprocess.run(["ffmpeg","-y","-hide_banner","-loglevel","error","-i","ac-on-solar-novoice-v5.mp4","-i","mix-v5.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","256k","-shortest","-movflags","+faststart","ac-on-solar-voiced-v5.mp4"],check=True)
