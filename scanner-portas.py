import socket

ip = input("Digite um ip: ")
port = input("digite uma porta: ")


socket.setdefaulttimeout(3)

s = socket.socket()
s.connect(ip,port)
ans = s.recv(1024)
print(ans)
s.close()