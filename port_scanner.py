"""Multithreaded TCP port scanner.

Only scan hosts you own or have permission to test.
"""
import argparse
import socket
from concurrent.futures import ThreadPoolExecutor


def is_open(ip, port, timeout=1):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((ip, port)) == 0


def scan_ports(ip, start, end, workers=100):
    ports = range(start, end + 1)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = pool.map(lambda port: is_open(ip, port), ports)
        return [port for port, found in zip(ports, results) if found]


def main():
    parser = argparse.ArgumentParser(description="Port scanner")
    parser.add_argument("target", help="Target IP address or hostname")
    parser.add_argument("start", type=int, help="Starting port number")
    parser.add_argument("end", type=int, help="Ending port number")
    args = parser.parse_args()

    if not 1 <= args.start <= args.end <= 65535:
        parser.error("Ports must be 1-65535, with start no greater than end.")

    try:
        ip = socket.gethostbyname(args.target)
    except socket.gaierror:
        parser.error(f"Could not resolve host: {args.target}")

    open_ports = scan_ports(ip, args.start, args.end)
    print(f"Open Ports: {open_ports}")


if __name__ == "__main__":
    main()
