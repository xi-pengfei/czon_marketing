"""Store bot credentials only on the server. No credentials in the repository."""
import getpass,paramiko,urllib.parse
webhook=getpass.getpass('粘贴钉钉 Webhook（不回显）：').strip()
secret=getpass.getpass('加签密钥（关键词模式直接回车）：').strip()
u=urllib.parse.urlsplit(webhook)
if u.scheme!='https' or u.hostname!='oapi.dingtalk.com' or u.path!='/robot/send' or not urllib.parse.parse_qs(u.query).get('access_token'):raise SystemExit('Webhook 地址不正确')
if (secret and not secret.startswith('SEC')) or any(c in webhook+secret for c in '\r\n"\\'):raise SystemExit('请使用加签密钥，不要填入换行或引号')
c=paramiko.SSHClient();c.load_system_host_keys();c.connect('39.107.50.7',username='root',password=getpass.getpass('服务器登录密码：'),look_for_keys=False,allow_agent=False,timeout=20)
s=c.open_sftp()
with s.file('/etc/czon-booking.env','w') as f:f.write('DINGTALK_WEBHOOK="'+webhook+'"\nDINGTALK_SECRET="'+secret+'"\n')
s.chmod('/etc/czon-booking.env',0o600);s.close()
i,o,e=c.exec_command('systemctl restart czon-booking && systemctl start czon-notify');o.read();status=o.channel.recv_exit_status();c.close()
print('已保存配置，待发送预约将自动尝试通知。请提交一次测试并检查群消息。' if status==0 else '配置已保存，但服务未正常启动，请联系维护人员检查。')
