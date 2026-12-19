"""Doimiy bepul o'zbek ovozi (MMS-TTS ONNX, Latin matn -> Kirill -> ovoz). Barcha videolarda BITTA ovoz.
Model: huggingface.co/davron112/mms-tts-uzb-cyrl-onnx (onnx/model.onnx, vocab.json) -> MMS_DIR.
Ishlatish: python3 -I tools/gen_voice.py <lines.txt> <assets/voice papkasi>"""
import json,re,sys,numpy as np,onnxruntime as ort
from scipy.io import wavfile
import os
D=os.environ.get('MMS_DIR','/tmp/claude-0/s/195938535866/scratchpad/tts/mms/')
voc=json.load(open(D+'vocab.json'))
sess=ort.InferenceSession(D+'onnx/model.onnx')
def lat2cyr(t):
    t=t.lower()
    for a in "’ʻʼ‘`´":t=t.replace(a,"'")
    t=re.sub(r"[«»\"“”]","",t)
    t=re.sub(r"\be","э",t)
    pairs=[("o'","ў"),("g'","ғ"),("sh","ш"),("ch","ч"),("yo","ё"),("yu","ю"),("ya","я"),("ye","е"),("ng","нг"),("ts","тс")]
    out="";i=0
    mp=dict(zip("abdfgiklmnoprstuvzqhxjy","абдфгиклмнопрстувзқҳхжй"))
    mp['e']='е'
    while i<len(t):
        for a,b in pairs:
            if t.startswith(a,i): out+=b;i+=len(a);break
        else:
            c=t[i]
            if c=="'": out+="ъ"
            elif c in mp: out+=mp[c]
            elif c in "эё": out+=c
            elif c in " 0123456789": out+=c
            elif c in ".,!?:;-–—": out+=" " if c in "" else ""
            else: out+=""
            i+=1
    return re.sub(r"\s+"," ",out).strip()
def tts(text,path,speed=1.0):
    cy=lat2cyr(text)
    ids=[0]
    for ch in cy:
        if ch in voc: ids+=[voc[ch],0]
    ids=np.array([ids],dtype=np.int64)
    w=sess.run(None,{'input_ids':ids,'attention_mask':np.ones_like(ids)})[0][0]
    wavfile.write(path,16000,(np.clip(w,-1,1)*32767).astype(np.int16))
    return cy,len(w)/16000
if __name__=='__main__':
    print(tts(sys.argv[1],sys.argv[2]))
