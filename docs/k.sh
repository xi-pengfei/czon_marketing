#!/bin/sh
# 给 ubuntu 用户加部署公钥：先删掉之前打错的行，再写入正确的公钥，最后列出指纹
F=/home/ubuntu/.ssh/authorized_keys
sed -i '/ioLYbP4I/d' $F
echo 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAILcL8Yw69Kf1HRdJY/WbBGjc8SBj+l70eTc+ioLYbP4I' >> $F
chown ubuntu:ubuntu $F && chmod 600 $F
ssh-keygen -lf $F
