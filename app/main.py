import socket

NOT_FOUND = "HTTP/1.1 404 Not Found\r\n\r\n"
SUCCESS = "HTTP/1.1 200 OK\r\n\r\n"

def request_response(conn: socket.socket,addr):
    req_stream = conn.recv(10000)
    req = req_stream.decode()
    req_comp = req.split('\r\n')
    req_line = req_comp[0].split(" ")
    request_path  = req_line[1]
    
    if request_path == "/":
        resp = SUCCESS
    else:
        resp = NOT_FOUND

    resp = resp.encode("utf-8")
    conn.sendall(resp)
    conn.close()


def main():
    print("Logs from your program will appear here!")
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    while True:
        conn, addr = server_socket.accept() 
        request_response(conn,addr)
        

if __name__ == "__main__":
    main()