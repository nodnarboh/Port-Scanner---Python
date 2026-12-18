import socket

target = "127.0.0.1"
first_port = 1
last_port = 8000
count = 0

print("Scanning", target)

for port in range(first_port, last_port + 1):
    s = socket.socket()
    s.settimeout(0.5)
    result = s.connect_ex((target, port))
    s.close()

    if result == 0:
        try:
            name = socket.getservbyport(port)
        except OSError:
            name = "unknown"
        print(port, "is open -", name)
        count = count + 1

print("Finished.", count, "open ports found")
