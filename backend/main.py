import io,os,re,time,uuid,threading
import cv2,fitz,numpy as np,pytesseract
from PIL import Image,ImageOps
from fastapi import FastAPI,UploadFile,File,Form,HTTPException
from fastapi.staticfiles import StaticFiles
from .profiles import PROFILES,ALIASES
from .validators import candidates,td3
app=FastAPI(title='NeuroOCR V33',version='33.0.0')
lock=threading.BoundedSemaphore(2)
Image.MAX_IMAGE_PIXELS=20000000
@app.get('/api/profiles')
def profiles(): return list(PROFILES)
@app.get('/api/health')
def health(): return {'status':'ok'}
def read_ocr(im):
    d=pytesseract.image_to_data(im,lang=os.getenv('OCR_LANG','eng'),config='--psm 6',output_type=pytesseract.Output.DICT,timeout=30)
    lines={}; scores=[]
    for i,t in enumerate(d['text']):
        if t.strip():
            lines.setdefault(tuple(d[k][i] for k in ('block_num','par_num','line_num')),[]).append(t)
            scores.append(max(0,float(d['conf'][i]))/100)
    return '\n'.join(' '.join(x) for x in lines.values()),sum(scores)/max(1,len(scores))
def field(values,critical=False):
    unique=set(v for v,s in values if v)
    if len(unique)!=1: return {'value':None,'status':'REVIEW_REQUIRED','confidence':0,'reason':'Conflicting readings' if unique else 'Not detected','candidates':sorted(unique)}
    v=next(iter(unique)); score=min(s for x,s in values if x==v); count=sum(x==v for x,s in values)
    accepted=count>=2 and score>=.8 if critical else score>=.65
    return {'value':v if accepted else None,'status':'HIGH_CONFIDENCE' if accepted else 'REVIEW_REQUIRED','confidence':round(score if accepted else 0,3),'candidates':[v],'evidence':{'passes_agreeing':count,'score_basis':'page OCR mean, not calibrated field accuracy'}}
def extract(passes,profile):
    text=passes[0][0]; combined='\n'.join(t for t,s in passes).lower()
    mrzs=[]
    for t,s in passes:
        lines=[x.replace(' ','') for x in t.splitlines()]
        mrzs.append((next((m for a,b in zip(lines,lines[1:]) if (m:=td3(a,b))),{}),s))
    ranks=sorted([(sum(k in combined for k in keys),name) for name,(keys,_) in PROFILES.items() if keys],reverse=True)
    if profile=='Auto Detect':
        valid=[m for m,s in mrzs if m]
        profile=('Malaysia Passport' if valid[0]['issuing_country']=='MYS' else 'International Passport / ICAO TD3') if valid else ranks[0][1] if ranks[0][0]>=2 and ranks[0][0]>ranks[1][0] else 'Unknown'
    fields={}
    for key in PROFILES.get(profile,([],[]))[1]:
        vals=[]
        for t,s in passes:
            if key=='identity_number': vals.extend((v,s) for v in candidates(t)); continue
            for label in ALIASES.get(key,[key.replace('_',' ')]):
                vals.extend((v.strip(),s) for v in re.findall(r'^\s*'+re.escape(label)+r'\s*[:：]\s*(.+)$',t,re.I|re.M))
        fields[key]=field(vals,key in {'identity_number','passport_number','registration_number','certificate_number','total','date_of_expiry'})
    if 'Passport' in profile:
        for key in set().union(*(m.keys() for m,s in mrzs)):
            vals=[(m[key],s) for m,s in mrzs if m.get(key)]
            vals.extend((v,0) for v in fields.get(key,{}).get('candidates',[]) if v not in {x for x,s in vals})
            fields[key]=field(vals,True)
    review=[k for k,v in fields.items() if v['status']=='REVIEW_REQUIRED']
    return {'document_type':profile,'fields':fields,'full_transcription':text,'tables':[],'review_fields':review,'review_required':bool(review or profile=='Unknown' or not text.strip()),'classification_confidence':None,'alternative_candidates':[n for s,n in ranks if s>=2]}
def pages(data):
    if data.startswith(b'%PDF-'):
        with fitz.open(stream=data,filetype='pdf') as doc:
            if doc.needs_pass or len(doc)>20: raise ValueError('Encrypted PDF or more than 20 pages')
            for p in doc:
                scale=min(2,4000/max(p.rect.width,p.rect.height)); pix=p.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False); yield Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    else:
        with Image.open(io.BytesIO(data)) as im:
            if im.format not in ('JPEG','PNG','WEBP') or im.width*im.height>20000000: raise ValueError('Unsupported image or excessive dimensions')
            yield ImageOps.exif_transpose(im).convert('RGB')
@app.post('/api/ocr')
def ocr(file:UploadFile=File(...),profile:str=Form('Auto Detect')):
    if profile not in PROFILES and profile!='Auto Detect': raise HTTPException(422,'Unknown profile')
    if file.content_type not in ('image/jpeg','image/png','image/webp','application/pdf'): raise HTTPException(415,'Unsupported MIME type')
    data=file.file.read(20*1024*1024+1)
    if len(data)>20*1024*1024: raise HTTPException(413,'File exceeds 20 MB')
    if not lock.acquire(False): raise HTTPException(429,'OCR busy; retry later')
    start=time.monotonic(); results=[]
    try:
        for i,im in enumerate(pages(data)):
            gray=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2GRAY)
            enhanced=cv2.createCLAHE(clipLimit=2,tileGridSize=(8,8)).apply(gray)
            result=extract([read_ocr(im),read_ocr(enhanced)],profile)
            result.update(page=i+1,quality={'blur':float(cv2.Laplacian(gray,cv2.CV_64F).var()),'brightness':float(gray.mean()),'contrast':float(gray.std())}); results.append(result)
        return {'success':True,'request_id':str(uuid.uuid4()),'processing_time_ms':round((time.monotonic()-start)*1000),'pages':results,'review_required':any(r['review_required'] for r in results)}
    except (ValueError,OSError,fitz.FileDataError,Image.DecompressionBombError): raise HTTPException(422,'Invalid or unsupported document')
    except RuntimeError: raise HTTPException(503,'OCR failed or timed out')
    finally: lock.release(); file.file.close()
if os.path.isdir('frontend/dist'): app.mount('/',StaticFiles(directory='frontend/dist',html=True),name='frontend')
