from backend.validators import nric,td3
from backend.main import extract,app
from fastapi.testclient import TestClient
from PIL import Image,ImageDraw,ImageFont
import io

def test_nric():
    assert nric('900101011234')=='900101-01-1234'
    assert nric('901301011234') is None

def test_conflict():
    r=extract([('900101-01-1234',.99),('900101-01-1235',.99)],'Malaysia MyKad — Front')
    assert r['fields']['identity_number']['value'] is None and r['review_required']

def test_td3():
    a='P<UTOERIKSSON<<ANNA<MARIA<<<<<<<<<<<<<<<<<<<';b='L898902C36UTO7408122F1204159ZE184226B<<<<<10'
    assert td3(a,b)['passport_number']=='L898902C3'
    assert td3(a,b[:-1]+'1') is None

def test_api():
    c=TestClient(app); assert c.get('/api/profiles').status_code==200
    assert c.post('/api/ocr',files={'file':('x.txt',b'abc','text/plain')}).status_code==415
    assert c.post('/api/ocr',files={'file':('x.png',b'abc','image/png')}).status_code==422

def test_real_ocr():
    im=Image.new('RGB',(1000,300),'white');d=ImageDraw.Draw(im);d.text((30,50),'INVOICE\nTotal: 123.45',font=ImageFont.truetype('DejaVuSans.ttf',48),fill='black');buf=io.BytesIO();im.save(buf,format='PNG')
    r=TestClient(app).post('/api/ocr',files={'file':('synthetic.png',buf.getvalue(),'image/png')});assert r.status_code==200;assert '123.45' in r.json()['pages'][0]['full_transcription']
