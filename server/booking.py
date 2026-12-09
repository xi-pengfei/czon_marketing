"""Durable booking intake. Run behind the loopback-only Nginx proxy."""
import base64, csv, hashlib, hmac, json, os, re, secrets, sqlite3, sys, time
import urllib.parse, urllib.request
from pathlib import Path
from flask import Flask, jsonify, request, make_response, render_template_string

DB = os.environ.get('BOOKING_DB', '/var/lib/czon-booking/bookings.sqlite3')
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 8192
NEEDS = {'kitting','delivery','margin','planning','sourcing','quality','equipment','inventory','drawings','deploy','other'}
ALLOWED = set(os.environ.get('BOOKING_ORIGINS', 'http://127.0.0.1:18770,http://localhost:18770,https://czon.cn,https://www.czon.cn').split(','))

def db():
    Path(DB).parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB, timeout=10)
    c.row_factory = sqlite3.Row
    c.execute('PRAGMA journal_mode=WAL')
    c.execute('''CREATE TABLE IF NOT EXISTS bookings (
      id TEXT PRIMARY KEY, created INTEGER NOT NULL, company TEXT NOT NULL,
      contact TEXT NOT NULL, needs TEXT NOT NULL, question TEXT NOT NULL,
      page TEXT NOT NULL, consent TEXT NOT NULL, payload_hash TEXT NOT NULL,
      ip_hash TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'pending',
      attempts INTEGER NOT NULL DEFAULT 0, next_attempt INTEGER NOT NULL DEFAULT 0,
      last_error TEXT NOT NULL DEFAULT '')''')
    c.commit()
    return c

def response_error(code, status=400):
    return jsonify(ok=False, error=code), status

@app.after_request
def headers(r):
    r.headers['Cache-Control'] = 'no-store'
    r.headers['X-Content-Type-Options'] = 'nosniff'
    return r

@app.get('/api/booking-token')
def token():
    token = secrets.token_urlsafe(32)
    r = jsonify(token=token)
    r.set_cookie('czon_csrf', token, httponly=True, samesite='Strict', max_age=3600,
                 secure=request.headers.get('X-Forwarded-Proto') == 'https', path='/api/')
    return r

@app.post('/api/bookings')
def submit():
    origin = request.headers.get('Origin', '')
    if origin not in ALLOWED: return response_error('origin',403)
    cookie = request.cookies.get('czon_csrf','')
    supplied = request.headers.get('X-CSRF-Token','') if request.is_json else request.form.get('csrf','')
    if not cookie or not hmac.compare_digest(cookie, supplied): return response_error('csrf',403)
    if request.is_json: d = request.get_json(silent=True)
    elif request.mimetype == 'application/x-www-form-urlencoded':
        d = dict(request.form); d['consent'] = d.get('consent') == 'on'; d['needs'] = []
    else: return response_error('content_type',415)
    if not isinstance(d,dict): return response_error('invalid')
    if d.get('website'): return response_error('invalid')
    def value(key, limit):
        v=d.get(key,'')
        if not isinstance(v,str) or len(v)>limit or any(ord(x)<32 and x not in '\n\t' for x in v): raise ValueError(key)
        return v.strip()
    try:
        company=value('company',120);contact=value('contact',160);question=value('question',300);page=value('page',200);key=value('requestId',80)
        if not company: raise ValueError('company')
        if not (re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',contact) or (re.fullmatch(r'[+\d() .\-]{6,40}',contact) and len(re.sub(r'\D','',contact))>=6)): raise ValueError('contact')
        needs=d.get('needs',[])
        if not isinstance(needs,list) or len(needs)>11 or any(not isinstance(n,str) or n not in NEEDS for n in needs): raise ValueError('needs')
        if not needs and not question: raise ValueError('needs')
        if d.get('consent') is not True: raise ValueError('consent')
        if not re.fullmatch(r'[A-Za-z0-9_-]{16,80}',key): raise ValueError('requestId')
    except ValueError as e:return response_error(str(e))
    payload=json.dumps([company,contact,sorted(set(needs)),question,page],ensure_ascii=False)
    digest=hashlib.sha256(payload.encode()).hexdigest()
    # Nginx overwrites X-Real-IP; the application only listens on loopback.
    ip_hash=hashlib.sha256(request.headers.get('X-Real-IP',request.remote_addr).encode()).hexdigest()
    now=int(time.time())
    with db() as c:
        c.execute('BEGIN IMMEDIATE')
        prior=c.execute('SELECT payload_hash FROM bookings WHERE id=?',(key,)).fetchone()
        if prior:
            if prior['payload_hash']!=digest:return response_error('request_conflict',409)
            return jsonify(ok=True,id=key)
        count=c.execute('SELECT count(*) FROM bookings WHERE ip_hash=? AND created>?',(ip_hash,now-600)).fetchone()[0]
        if count>=5:return response_error('rate_limit',429)
        c.execute('INSERT INTO bookings (id,created,company,contact,needs,question,page,consent,payload_hash,ip_hash) VALUES (?,?,?,?,?,?,?,?,?,?)',
                  (key,now,company,contact,json.dumps(needs),question,page,'contact-v1',digest,ip_hash))
    if not request.is_json:
        return '<meta charset="utf-8"><h1>预约已保存</h1><p>预约编号：'+key+'</p><p><a href="/">返回首页</a></p>',201
    return jsonify(ok=True,id=key),201

@app.get('/api/booking-form')
def basic_form():
    t=secrets.token_urlsafe(32)
    r=make_response(render_template_string('''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>预约 FDE</title><body style="max-width:600px;margin:40px auto;padding:20px;font:18px/1.7 sans-serif"><h1>预约 FDE</h1><form action="/api/bookings" method="post"><input type="hidden" name="csrf" value="{{token}}"><input type="hidden" name="requestId" value="{{key}}"><input type="hidden" name="page" value="/api/booking-form"><p><label>客户名称（必填）<br><input name="company" required maxlength="120"></label></p><p><label>电话或邮箱（必填）<br><input name="contact" required maxlength="160"></label></p><p><label>预约需求（必填）<br><textarea name="question" required maxlength="300"></textarea></label></p><p><label><input name="consent" type="checkbox" required>我同意知远驭盛保存上述资料并发送至内部钉钉群，用于联系本次预约。</label></p><button type="submit">提交预约</button></form></body></html>''',token=t,key=secrets.token_hex(16)))
    r.set_cookie('czon_csrf',t,httponly=True,samesite='Strict',max_age=3600,secure=request.headers.get('X-Forwarded-Proto')=='https',path='/api/')
    return r

@app.errorhandler(413)
def too_large(e):return response_error('too_large',413)

@app.get('/api/health')
def health():
    with db() as c:c.execute('SELECT 1').fetchone()
    return jsonify(ok=True)

def notify_once():
    webhook=os.environ.get('DINGTALK_WEBHOOK','').strip();secret=os.environ.get('DINGTALK_SECRET','').strip()
    if not webhook:return 0
    u=urllib.parse.urlsplit(webhook)
    if u.scheme!='https' or u.hostname!='oapi.dingtalk.com' or u.path!='/robot/send' or u.port not in (None,443):raise ValueError('Invalid DingTalk endpoint')
    with db() as c:rows=c.execute("SELECT * FROM bookings WHERE status='pending' AND next_attempt<=? ORDER BY created LIMIT 10",(int(time.time()),)).fetchall()
    for row in rows:
        url=webhook
        if secret:
            stamp=str(int(time.time()*1000))
            sign=base64.b64encode(hmac.new(secret.encode(),(stamp+'\n'+secret).encode(),hashlib.sha256).digest()).decode()
            url+='&'+urllib.parse.urlencode({'timestamp':stamp,'sign':sign})
        text='czon 官网预约\n编号：'+row['id']+'\n客户：'+row['company']+'\n联系：'+row['contact']+'\n需求：'+', '.join(json.loads(row['needs']))+'\n描述：'+row['question']+'\n提交时间（UTC）：'+time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(row['created']))
        data=json.dumps({'msgtype':'text','text':{'content':text},'at':{'isAtAll':False}}).encode()
        error=''
        try:
            req=urllib.request.Request(url,data=data,headers={'Content-Type':'application/json'},method='POST')
            with urllib.request.urlopen(req,timeout=12) as r:result=json.load(r)
            if result.get('errcode')!=0:raise RuntimeError('DingTalk code '+str(result.get('errcode')))
        except Exception as e:
            # Never persist exception strings that may contain a credential-bearing URL.
            error=str(e)[:80] if isinstance(e,RuntimeError) and str(e).startswith('DingTalk code ') else type(e).__name__
        with db() as c:
            attempts=row['attempts']+1
            c.execute('UPDATE bookings SET status=?,attempts=?,next_attempt=?,last_error=? WHERE id=?',
                      ('pending' if error else 'sent',attempts,int(time.time())+min(3600,60*2**min(attempts,6)),error,row['id']))
    return len(rows)

def export():
    w=csv.writer(sys.stdout);w.writerow(['id','created_utc','company','contact','needs','question','page','notification'])
    with db() as c:
        for r in c.execute('SELECT * FROM bookings ORDER BY created'):
            vals=[r['id'],time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(r['created'])),r['company'],r['contact'],r['needs'],r['question'],r['page'],r['status']]
            w.writerow(["'"+v if v.lstrip().startswith(('=','+','-','@')) else v for v in vals])

if __name__=='__main__':
    if '--notify' in sys.argv:notify_once()
    elif '--export' in sys.argv:export()
    else:app.run(host='127.0.0.1',port=8091)
