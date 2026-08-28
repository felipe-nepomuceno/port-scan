import socket

ip = input("Digite um ip: ")
port = input("digite uma porta: ")

socket.setdefaulttimeout(3)

try:
    s = socket.socket()
    s.connect(ip,port)
    ans = s.recv(1024)
    print(ans)
    s.close()

except Exception as err:
    print(err)