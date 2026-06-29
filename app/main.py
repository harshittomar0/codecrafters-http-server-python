# To do -> leave these for now
# - refator response
# - fix  resp = f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(header_dict["user-agent"][0])}\r\n\r\n{header_dict["user-agent"][0]}"

from ast import Not
from pathlib import Path
import socket
import threading
import sys
import os
import gzip

NOT_FOUND = "HTTP/1.1 404 Not Found\r\n\r\n"
SUCCESS = "HTTP/1.1 200 OK\r\n\r\n"
ROOT = "NOT_SET"
CLRF = "\r\n"
CREATED = "HTTP/1.1 201 Created\r\n\r\n"

#           HTTP Structure 
# [Method] [Request-URI] [HTTP-Version] CRLF
# [Header-Name]: [Header-Value] CRLF
# [Header-Name]: [Header-Value] CRLF
# CRLF
# [Optional Message Body]

# $ curl -v -H "Accept-Encoding: gzip" http://localhost:4221/echo/abc | hexdump -C

def http_parser(req:str):
    method , request_path = "",""
    req_comp = req.split(CLRF)
    status_line  = req_comp[0]
    status_comp = status_line.split(" ")
    if len(status_comp)!=3:
        raise Exception("invalid http foramt")
    
    method , request_path = status_comp[0],status_comp[1]
    if status_comp[2]!= "HTTP/1.1":
        raise Exception("invalid http foramt")

    header_dict : dict[str,list[str]]= {}
    body:str = ""

    for ind,val in enumerate(req_comp[1:]):
        if val == "":
           if ind+2 != len(req_comp):
            body = (CLRF).join(req_comp[ind+2:])
           break 
        l = val.split(":")
        header_dict[l[0].lower()] = ((":").join(l[1:])).split(",")
        header_dict[l[0].lower()] = list(map(lambda x: x.strip(), header_dict[l[0].lower()]))
    
    return method , request_path , header_dict , body


def get_file(file_name:str):
    if ROOT!="NOT_SET":
        path = os.path.join(ROOT,file_name)
        if os.path.exists(path=path):
            with open(path, "r", encoding="utf-8") as file:
                content = file.read()
                return f"HTTP/1.1 200 OK\r\nContent-Type: application/octet-stream\r\nContent-Length: {len(content)}\r\n\r\n{content}"
    return NOT_FOUND



# HTTP/1.1 200 OK
# Content-Encoding: gzip
# Content-Type: text/plain
# Content-Length: 23

# 1F 8B 08 00 00 00 00 00  // This is the hexadecimal representation of the body.
# 00 03 4B 4C 4A 06 00 C2  // It should actually be sent as binary data.
# 41 24 35 03 00 00 00

def get_request(request_path: str,header_dict: dict[str, list[str]],body:str) -> bytes:
    if request_path.startswith("/echo/"):
        str_body = request_path[6:]
        if "Accept-Encoding".lower() in header_dict and "gzip" in header_dict["accept-encoding"]:
            comp_body = gzip.compress(str_body.encode())
            resp = f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Encoding: gzip\r\nContent-Length: {len(comp_body)}\r\n\r\n".encode("utf-8")+comp_body
            return resp
        else:
            resp = f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(str_body)}\r\n\r\n{str_body}"
    elif request_path.startswith("/user-agent"):
        resp = f"HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: {len(header_dict["user-agent"][0])}\r\n\r\n{header_dict["user-agent"][0]}"
    elif request_path.startswith("/files/"):
        filepath = request_path[7:]
        resp = get_file(filepath)
    elif request_path=="/" :
        resp = SUCCESS
    else:
        resp = NOT_FOUND
    return resp.encode("utf-8")


def post_request(request_path: str,header_dict: dict[str, list[str]],body:str) -> bytes:
    if request_path.startswith("/files/"):
        filepath = request_path[7:]
        path = os.path.join(ROOT,filepath)
        with open(path, "w",encoding="utf-8") as file:
            file.write(body)
        return CREATED.encode("utf-8")
    
    return NOT_FOUND.encode("utf-8")

# curl -v http://localhost:4221/user-agent -H "User-Agent: pear/blueberry-orange"

def request_response(conn: socket.socket,addr) :
    req_stream = conn.recv(10000)
    req = req_stream.decode()
    
    try:
        method , request_path, header_dict,body = http_parser(req)
        print(method , request_path, header_dict,body)
        match method:
            case "GET":
                resp = get_request(request_path,header_dict,body)
            case "POST":
                resp = post_request(request_path,header_dict,body)
            case _:
                raise Exception("Unknown Method")
    except Exception as e:
        print(e)
        conn.close()
        return

    conn.sendall(resp)
    conn.close()


# for each clinet we are using one seperate thread per client 
def main():
    print("Logs from your program will appear here!")
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)

    # flags
    for ind,val in enumerate(sys.argv):
        if val == "--directory":
            if ind+1 != len(sys.argv):
               global ROOT 
               ROOT = sys.argv[ind+1]
            break

    while True:
        conn, addr = server_socket.accept() 
        t= threading.Thread(target=request_response,args=(conn,addr))
        t.start()
        

if __name__ == "__main__":
    main()