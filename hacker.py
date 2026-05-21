import socket

target=input("enter target ip:")
start_port=int(input("start port:"))
end_port=int(input("end port"))

print(f"\nscanning {target}...")

for port in range (start_port,end_port + 1):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(1)

    result=s.connect_ex((target,port))

    if result==0:
        print(f"port{port}is open")

        s.close()

print("scan complet!")