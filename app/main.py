from re import split
import socket

NOT_FOUND = "HTTP/1.1 404 Not Found\r\n\r\n"
SUCCESS = "HTTP/1.1 200 OK\r\n\r\n"

# GET
# /user-agent
# HTTP/1.1
# \r\n

# Host: localhost:4221\r\n
# User-Agent: foobar/1.2.3\r\n  // Read this value
# Accept: */*\r\n
# \r\n

# Request body

def http_parser(req:str):
    method , request_path = "",""
    req_comp = req.split("\r\n")
    
    status_line  = req_comp[0]
    status_comp = status_line.split(" ")
    if len(status_comp)!=3:
        raise Exception("invalid http foramt")
    
    method , request_path = status_comp[0],status_comp[1]
    if status_comp[2]!= "HTTP/1.1":
        raise Exception("invalid http foramt")
    
    # if len(req_comp)<2:
    #     raise Exception("invalid http foramt")
    
    header_dict = {}
    print("#1",req_comp[1:])
    for it in req_comp[1:]:
        print("#2", it)
        if it == "":
            break
        l = ":".split(it)
        print("#3",l)
        if len(l)!=1:
            raise Exception("invalid http foramt")
        header_dict[l[0].lower()] = (":").join(l[1:])
    print(method,request_path)
    print(header_dict)
    return method , request_path , header_dict 


def get_request(request_path: str,header_dict: dict[str, str]) -> str:
    if request_path.startswith("/echo/"):
        str_body = request_path[6:]
        resp = f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(str_body)}\r\n\r\n{str_body}"
    elif request_path.startswith("/user-agent"):
        resp = f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(header_dict["user-agent"])}\r\n\r\n{header_dict["user-agent"]}"
    elif request_path=="/" :
        resp = SUCCESS
    else:
        resp = NOT_FOUND
    return resp

def request_response(conn: socket.socket,addr) :
    req_stream = conn.recv(10000)
    req = req_stream.decode()
    

    try:
        method , request_path, header_dict = http_parser(req)
        match method:
            case "GET":
                resp = get_request(request_path,header_dict)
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