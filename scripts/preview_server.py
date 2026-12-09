"""Authenticated SSH tunnel. Password is prompted, never saved."""
import getpass,paramiko,select,socketserver,threading
c=paramiko.SSHClient();c.load_system_host_keys()
c.connect('39.107.50.7',username='root',password=getpass.getpass('服务器登录密码（输入不显示）：'),look_for_keys=False,allow_agent=False,timeout=20)
c.get_transport().set_keepalive(20)
class Handler(socketserver.BaseRequestHandler):
 def handle(self):
  try:
   ch=c.get_transport().open_channel('direct-tcpip',('127.0.0.1',8080),self.request.getpeername())
   with ch:
    while True:
     r,_,_=select.select([self.request,ch],[],[],30)
     for source in r:
      data=source.recv(32768)
      if not data:return
      (ch if source is self.request else self.request).sendall(data)
  except (OSError,EOFError,paramiko.SSHException):pass
class Server(socketserver.ThreadingTCPServer):
 allow_reuse_address=True
 daemon_threads=True
print('测试首页：http://127.0.0.1:18770/\n预约表单：http://127.0.0.1:18770/book-fde/\n保持此窗口运行；Ctrl+C 关闭安全连接。',flush=True)
with Server(('127.0.0.1',18770),Handler) as server:
 try:server.serve_forever()
 except KeyboardInterrupt:pass
c.close()
