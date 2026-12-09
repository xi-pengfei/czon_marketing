"""Upload generated site + booking service. Run with uv --with paramiko."""
import getpass,paramiko,pathlib,posixpath,time
root=pathlib.Path(__file__).resolve().parents[1]
c=paramiko.SSHClient();c.load_system_host_keys();c.connect('39.107.50.7',username='root',password=getpass.getpass('服务器登录密码：'),look_for_keys=False,allow_agent=False,timeout=20);c.get_transport().set_keepalive(20)
def run(cmd):
 i,o,e=c.exec_command(cmd,timeout=300)
 for line in o:print(line,end='',flush=True)
 errors=e.read().decode();status=o.channel.recv_exit_status()
 if status:raise RuntimeError('Remote setup failed: '+errors)
run('DEBIAN_FRONTEND=noninteractive apt-get install -y python3-flask gunicorn && (id czonbooking >/dev/null 2>&1 || useradd --system --home /var/lib/czon-booking --shell /usr/sbin/nologin czonbooking)')
run('install -d -m 750 -o czonbooking -g czonbooking /var/lib/czon-booking; mkdir -p /opt/czon-booking /var/www/czon/releases; test -e /etc/czon-booking.env || install -m 600 /dev/null /etc/czon-booking.env')
s=c.open_sftp()
def mkdir(p):
 try:s.stat(p)
 except FileNotFoundError:mkdir(posixpath.dirname(p));s.mkdir(p)
release='/var/www/czon/releases/'+time.strftime('%Y%m%d-%H%M%S')
site=root/'docs/web' if (root/'docs/web').exists() else root/'site'
for p in site.rglob('*'):
 if p.is_file():
  target=release+'/'+str(p.relative_to(site));mkdir(posixpath.dirname(target));s.put(str(p),target)
for name in ['booking.py']:
 s.put(str(root/'server'/name),'/opt/czon-booking/'+name)
for name in ['czon-booking.service','czon-notify.service','czon-notify.timer']:
 s.put(str(root/'server'/name),'/etc/systemd/system/'+name)
s.put(str(root/'server/nginx-czon.conf'),'/etc/nginx/sites-available/czon')
s.close()
run('ln -sfn '+release+' /var/www/czon/current; systemctl daemon-reload; systemctl enable --now czon-booking czon-notify.timer; systemctl restart czon-booking; nginx -t && systemctl reload nginx')
run('sleep 2; curl -fsS http://127.0.0.1:8080/api/health; systemctl is-active czon-booking; systemctl is-active czon-notify.timer')
c.close();print('\n部署完成：'+release)
