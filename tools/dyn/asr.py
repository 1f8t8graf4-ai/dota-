# Распознавание речи с временем слов (faster-whisper turbo, CPU int8). Расшифровки — только в скретчпад (чужой текст).
import sys, json, os, subprocess, numpy as np
from faster_whisper import WhisperModel
vids=sys.argv[2:]; out=sys.argv[1]; os.makedirs(out,exist_ok=True)
m=WhisperModel('turbo',device='cpu',compute_type='int8',cpu_threads=4)
for v in vids:
    id=os.path.basename(v)[:-4]; o=os.path.join(out,id+'.json')
    if os.path.exists(o): continue
    pcm=subprocess.run(['ffmpeg','-v','error','-i',v,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    a=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
    segs,info=m.transcribe(a,language='ru',word_timestamps=True,vad_filter=False,beam_size=5,condition_on_previous_text=True)
    S=[]
    for s in segs:
        S.append({'a':round(s.start,2),'b':round(s.end,2),'t':s.text.strip(),'w':[[round(w.start,2),round(w.end,2),w.word.strip(),round(w.probability,2)] for w in (s.words or [])]})
    json.dump({'id':id,'dur':len(a)/16000,'segs':S},open(o,'w'),ensure_ascii=False)
    print(id,'segs',len(S),'words',sum(len(s['w']) for s in S),flush=True)
