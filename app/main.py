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


def get_request(request_path: str, header_dict: dict[str, list[str]], body: str, persist: bool) -> bytes:
    extra = {} if persist else {"Connection": "close"}

    if request_path.startswith("/echo/"):
        str_body = request_path[6:]
        if "accept-encoding" in header_dict and "gzip" in header_dict["accept-encoding"]:
            comp_body = gzip.compress(str_body.encode())
            return build(200, "Content-Type: text/plain\r\nContent-Encoding: gzip\r\n",
                         {"Content-Length": str(len(comp_body)), **extra}, comp_body)
        return build(200, "Content-Type: text/plain\r\n",
                     {"Content-Length": str(len(str_body)), **extra}, str_body.encode())
    elif request_path.startswith("/user-agent"):
        ua = header_dict["user-agent"][0]
        return build(200, "Content-Type: text/plain\r\n",
                     {"Content-Length": str(len(ua)), **extra}, ua.encode())
    elif request_path.startswith("/files/"):
        return get_file(request_path[7:]).encode("utf-8")
    elif request_path == "/":
        return build(200, "", extra, b"")
    return build(404, "", extra, b"")


def post_request(request_path: str, header_dict: dict[str, list[str]], body: str, persist: bool) -> bytes:
    extra = {} if persist else {"Connection": "close"}
    if request_path.startswith("/files/"):
        path = os.path.join(ROOT, request_path[7:])
        with open(path, "w", encoding="utf-8") as file:
            file.write(body)
        return build(201, "", extra, b"")
    return build(404, "", extra, b"")


def build(status, headerstring , header_toadd, body:bytes)->bytes:
    if status==200:
        status_line = "HTTP/1.1 200 OK"
    elif status==201:
        status_line = "HTTP/1.1 201 Created"
    elif status==404:
        status_line = "HTTP/1.1 404 Not Found"
    else:
        raise Exception("status not supported")

    for it in header_toadd:
        headerstring+=it+": "+header_toadd[it]+CLRF

    header_string = status_line + CLRF + headerstring + CLRF

    if status==200:
        return header_string.encode('utf-8') + body 
    else:
        return header_string.encode()
        
def request_response(conn: socket.socket, addr, persist: bool = True):
    req_stream = conn.recv(10000)
    req = req_stream.decode()

    try:
        method, request_path, header_dict, body = http_parser(req)
        if "connection" in header_dict and "close" in header_dict["connection"]:
            persist = False

        match method:
            case "GET":
                resp = get_request(request_path, header_dict, body, persist)
            case "POST":
                resp = post_request(request_path, header_dict, body, persist)
            case _:
                raise Exception("Unknown Method") 
            
        conn.sendall(resp)

    except Exception as e:
        print(e)
   
    if persist:
        request_response(conn,addr,False)
    else:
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