import re
from datetime import date

def valid_date(s):
    if not re.fullmatch(r'[0-9]{6}',s): return False
    for century in (1900,2000):
        try: date(century+int(s[:2]),int(s[2:4]),int(s[4:])); return True
        except ValueError: pass
    return False

def nric(s):
    if not re.fullmatch(r'[0-9]{6}(?:-[0-9]{2}-|[0-9]{2})[0-9]{4}',s): return None
    s=s.replace('-','')
    return f'{s[:6]}-{s[6:8]}-{s[8:]}' if valid_date(s[:6]) else None

def candidates(text):
    return {v for x in re.findall(r'(?<!\w)[0-9]{6}(?:-[0-9]{2}-|[0-9]{2})[0-9]{4}(?!\w)',text) if (v:=nric(x))}

def check(s):
    return str(sum(('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'.index(c) if c!='<' else 0)*[7,3,1][i%3] for i,c in enumerate(s))%10)

def td3(a,b):
    if not re.fullmatch(r'P[A-Z<][A-Z]{3}[A-Z<]{39}',a) or not re.fullmatch(r'[A-Z0-9<]{44}',b): return None
    if not re.fullmatch(r'[A-Z]{3}',b[10:13]) or b[20] not in 'MFX<' or not valid_date(b[13:19]) or not valid_date(b[21:27]): return None
    if any(check(s)!=d for s,d in [(b[:9],b[9]),(b[13:19],b[19]),(b[21:27],b[27]),(b[:10]+b[13:20]+b[21:43],b[43])]): return None
    if b[42]!=check(b[28:42]) and not (b[28:42]=='<'*14 and b[42]=='<'): return None
    names=a[5:].split('<<',1)
    return dict(passport_number=b[:9].rstrip('<'),issuing_country=a[2:5],nationality=b[10:13],surname=names[0].replace('<',' ').strip(),given_names=names[-1].replace('<',' ').strip() if len(names)>1 else None,date_of_birth=b[13:19],gender=b[20],date_of_expiry=b[21:27],mrz_line_1=a,mrz_line_2=b)
