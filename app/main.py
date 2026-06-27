from base64 import encode
import socket
from xml.dom import NOT_FOUND_ERR 

NOT_FOUND = "HTTP/1.1 404 Not Found\r\n\r\n"
SUCCESS = "HTTP/1.1 200 OK\r\n\r\n"

def is_http(req:str)->bool:
    return True

def request_response(conn: socket.socket,addr):
    req = conn.recv(10000)
    http_req = req.decode()

    # if not is_http(http_req):
    #     pass

    req = http_req.split('\r\n')
    l = req[0].split(" ")
    request_path  = l[1]
    
    if request_path == "/":
        resp = SUCCESS
    else:
        resp = NOT_FOUND

    resp = resp.encode("utf-8")
    conn.send(resp,0)
    conn.close()

def main():
    print("Logs from your program will appear here!")
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    while True:
        conn, addr = server_socket.accept() 
        request_response(conn,addr)
        
if __name__ == "__main__":
    main()