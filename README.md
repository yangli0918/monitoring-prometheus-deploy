# 镜像说明
```
该镜像作用是部署prometheus client端
架构为prometheus client监控本地node_exporter、metrics然后将数据发送至server prometheus存储展示
```

# 版本信息

|镜像版本|功能列表|备注|
|---|---|---| 
|prometheus-deploy:v1|prometheus client端自动化部署|使用operator v0.9版本，仅支持k8s 1.21系列部署|

---

# 启动命令
```text
docker run -dit --name=client-prometheus -p 5000:5000 --restart always prometheus-deploy:v1
```


---

# 访问链接
http://127.0.0.1:5000 

---

# 填写内容说明
```
服务器 IP：需要部署client端的服务器 
用户名：服务器账号
密码：服务器密码
数据目录：远程安装目录
主机角色：Grafana需要显示的服务名称
远程主机[IP:Port]: Server的IP:PORT
```



