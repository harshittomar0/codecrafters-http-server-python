import socket

NOT_FOUND = "HTTP/1.1 404 Not Found\r\n\r\n"
SUCCESS = "HTTP/1.1 200 OK\r\n\r\n"

def http_parser(req:str):
    method , request_path , headers , body = "","","",""
    req_comp = req.split("\r\n")
    if len(req_comp)==0:
        raise Exception("invalid http request")
    
    status_line  = req_comp[0]
    status_comp = status_line.split(" ")
    if len(status_comp)!=3:
        raise Exception("invalid Status Line")
    
    method , request_path = status_comp[0],status_comp[1]
    if status_comp[2]!= "HTTP/1.1":
        raise Exception("we use HTTP/1.1 only")
    
    # we parse other things later
    
    return method , request_path , headers , body


def get_request(request_path: str) -> str:
    if request_path.startswith("/echo/"):
        str_body = request_path[6:]
        resp = f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(str_body)}\r\n\r\n{str_body}"
    elif request_path=="/" :
        resp = SUCCESS
    else:
        resp = NOT_FOUND
    return resp

def request_response(conn: socket.socket,addr) :
    req_stream = conn.recv(10000)
    req = req_stream.decode()
    method , request_path, header, body = http_parser(req)

    try:
        match method:
            case "GET":
                resp = get_request(request_path)
            case _:
                raise Exception("Unknown Method")
    
    except Exception as e:
        print(e)
        conn.close()
        return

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