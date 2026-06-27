import socket 

def request_response(conn: socket.socket,addr):
    req = conn.recv(10000)
    resp = "HTTP/1.1 200 OK\r\n\r\n"
    resp = resp.encode("utf-8")
    conn.send(resp,0)

def main():
    print("Logs from your program will appear here!")
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    while True:
        conn, addr = server_socket.accept() 
        request_response(conn,addr)
        
if __name__ == "__main__":
    main()
