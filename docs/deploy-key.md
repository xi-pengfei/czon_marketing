# 服务器加部署公钥

用 root 登录 106.52.223.131，点代码框右上角的复制按钮，粘贴执行：

```
sed -i '/ioLYbP4I/d' /home/ubuntu/.ssh/authorized_keys && curl -fsS https://raw.githubusercontent.com/xi-pengfei/czon_marketing/main/docs/deploy.pub >> /home/ubuntu/.ssh/authorized_keys && chown ubuntu:ubuntu /home/ubuntu/.ssh/authorized_keys && chmod 600 /home/ubuntu/.ssh/authorized_keys && ssh-keygen -lf /home/ubuntu/.ssh/authorized_keys
```

输出里有这一行就成功了：

```
SHA256:YGwFV6hVetP3/ia+311BymNAwysWtDguoLiK3FdUOrI
```

如果 curl 报错（连不上 GitHub），用下面这条代替，它不需要联网，公钥直接写在命令里：

```
sed -i '/ioLYbP4I/d' /home/ubuntu/.ssh/authorized_keys && echo 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAILcL8Yw69Kf1HRdJY/WbBGjc8SBj+l70eTc+ioLYbP4I' >> /home/ubuntu/.ssh/authorized_keys && chown ubuntu:ubuntu /home/ubuntu/.ssh/authorized_keys && chmod 600 /home/ubuntu/.ssh/authorized_keys && ssh-keygen -lf /home/ubuntu/.ssh/authorized_keys
```
