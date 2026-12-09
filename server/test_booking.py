import os,tempfile,unittest,json,sqlite3
from unittest.mock import patch
os.environ['BOOKING_DB']=tempfile.mktemp(suffix='.sqlite')
import booking
class BookingTest(unittest.TestCase):
 def setUp(self):
  with booking.db() as c:c.execute('DELETE FROM bookings')
  self.c=booking.app.test_client();self.token=self.c.get('/api/booking-token').json['token']
  self.headers={'Origin':'http://127.0.0.1:18770','X-CSRF-Token':self.token}
  self.payload={'company':'集成测试','contact':'test@example.com','needs':['kitting'],'question':'测试','consent':True,'page':'/book-fde/','requestId':'test0000000000000001'}
 def post(self,p=None,h=None):return self.c.post('/api/bookings',json=p or self.payload,headers=h or self.headers)
 def test_save_and_idempotency(self):
  self.assertEqual(self.post().status_code,201);self.assertEqual(self.post().status_code,200)
  with booking.db() as c:self.assertEqual(c.execute('select count(*) from bookings').fetchone()[0],1)
  self.assertEqual(self.post(dict(self.payload,company='changed')).status_code,409)
 def test_invalid_and_csrf(self):
  self.assertEqual(self.post(h={'Origin':'https://evil.example'}).status_code,403)
  for k,v in [('company',''),('contact','abc@'),('consent',False),('needs',['bad']),('company','x'*121)]:self.assertEqual(self.post(dict(self.payload,**{k:v})).status_code,400)
 def test_rate(self):
  for i in range(5):self.assertEqual(self.post(dict(self.payload,requestId='test00000000000000'+str(i))).status_code,201)
  self.assertEqual(self.post(dict(self.payload,requestId='test0000000000000099')).status_code,429)
 def test_notifications(self):
  self.post()
  class Resp:
   def __enter__(self):return self
   def __exit__(self,*a):pass
   def read(self):return b'{"errcode":0}'
  with patch.dict(os.environ,{'DINGTALK_WEBHOOK':'https://oapi.dingtalk.com/robot/send?access_token=test','DINGTALK_SECRET':'test'}):
   with patch('urllib.request.urlopen',side_effect=TimeoutError):booking.notify_once()
   with booking.db() as c:
    row=c.execute('select status,attempts from bookings').fetchone();self.assertEqual(tuple(row),('pending',1));c.execute('update bookings set next_attempt=0')
   with patch('urllib.request.urlopen',return_value=Resp()) as sender:
    booking.notify_once();self.assertIn('sign=',sender.call_args[0][0].full_url)
   with booking.db() as c:self.assertEqual(c.execute('select status from bookings').fetchone()[0],'sent')
 def test_nojs(self):
  import re
  html=self.c.get('/api/booking-form').text
  csrf=re.search('name="csrf" value="([^"]+)',html)[1]
  p=dict(self.payload,csrf=csrf,consent='on',question='测试',needs=[])
  r=self.c.post('/api/bookings',data=p,headers={'Origin':'http://127.0.0.1:18770'})
  self.assertEqual(r.status_code,201)
if __name__=='__main__':unittest.main()
