import argparse
import socket

# Create the parser and add necessary arguments
parser = argparse.ArgumentParser(description = 'Port Scanner')
group = parser.add_mutually_exclusive_group(required = True)
parser.add_argument('ipaddress', help = 'target IPv4 address')
group.add_argument('-c', action = 'store_true', dest = 'common', help = 'scan only well-known ports (0-1023)')
group.add_argument('-r', type = int, nargs = 2, dest = 'range', help = 'specify range of ports to scan')
group.add_argument('-p', type = int, nargs = '+', dest = 'ports', help = 'specify ports to scan')
args = parser.parse_args()
