# Port Scanner

A multithreaded TCP port scanner written in Python, using only the standard library.

## Requirements

Python 3.6 or newer.

## Usage

    python3 port_scanner.py <target> <start> <end>

Example:

    $ python3 port_scanner.py 127.0.0.1 1 1024
    Open Ports: [631]

## How it works

- `socket` attempts a TCP connection to each port
- `ThreadPoolExecutor` checks up to 100 ports concurrently
- `argparse` provides the command-line interface

## Limitations

TCP and IPv4 only. A port not listed as open may be closed or filtered.

## Responsible use

Only scan systems you own or have permission to test.
