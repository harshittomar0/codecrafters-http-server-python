import socket

def recieve_print(conn,addr):
    buff_sz = 1000
    data = conn.recv(buff_sz)
    print(data.decode())
    conn.close()
    
def main():
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
    s.bind(("0.0.0.0",8080))
    s.listen()
    while True:
        conn, addr = s.accept()
        recieve_print(conn,addr)

if __name__ == "__main__": 
    main()

# Good session. You went from zero to a working TCP server — and debugged it yourself most of the way. That's the right muscle to build.

# Quick honest feedback: you're good at taking hints and making the leap. The weak spot I noticed — you sometimes jump to writing code before fully understanding what a function takes as input. Slow down there, read the signature first.

# To go deeper: read the Python socket HOWTO — specifically the section on handling multiple clients. That's the next wall you'll hit in your HTTP server.

# Now go build it.