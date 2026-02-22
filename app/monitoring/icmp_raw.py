import socket
import struct
import time
import os

ICMP_ECHO_REQUEST = 8

def checksum(source_string):
    sum = 0
    count_to = (len(source_string) // 2) * 2
    count = 0

    while count < count_to:
        this_val = source_string[count + 1] * 256 + source_string[count]
        sum = sum + this_val
        sum = sum & 0xffffffff
        count = count + 2
    
    if count_to < len(source_string):
        sum = sum + source_string[-1]
        sum = sum & 0xffffffff
    
    sum = (sum >> 16) + (sum & 0xffff)
    sum = sum + (sum >> 16)
    answer = ~sum
    answer = answer & 0xffff
    answer = answer >> 8 | (answer << 8 & 0xff00)

    return answer

def ping (host, timeout=4):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
        sock.settimeout(timeout)

        packet_id = os.getpid() & 0xFFFF
        sequence = 1

        header = struct.pack("bbHHh", ICMP_ECHO_REQUEST, 0, 0, packet_id, sequence)
        data = struct.pack("d", time.time())

        chksum = checksum(header + data)

        header = struct.pack("bbHHh", ICMP_ECHO_REQUEST, 0, chksum, packet_id, sequence)
        packet = header + data

        start_time = time.time()
        sock.sendto(packet, (host,1))

        recv_packet, addr = sock.recvfrom(1024)
        end_time = time.time()

        latency = (end_time - start_time) * 1000

        sock.close()

        return {
            "success": True,
            "latency_ms": round(latency, 2)
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
    
if __name__ == "__main__":
    result = ping ("127.0.0.1")
    print(result)
