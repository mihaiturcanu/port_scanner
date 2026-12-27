import argparse
import socket

def check_range(start_port, end_port):
	if((start_port >= end_port) or (start_port not in range(1, 65536)) or (end_port not in range(1, 65536))):
		print("Invalid port range")
		return 0
	return 1

def scan_ports(start_port, end_port, ip):
	for port in range(start_port, end_port):
		with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
			sock.settimeout(1)
			result = sock.connect_ex((ip, port))
			if (result == 0):
				service = get_service(port)
				print(f"[OPEN] {port} - {service}")

def get_service(port):
	try:
		service = socket.getservbyport(port)
	except:
		service = "Unknown"
	return service

# Create the parser and add necessary arguments
parser = argparse.ArgumentParser(description = 'Port Scanner')
group = parser.add_mutually_exclusive_group(required = True)
parser.add_argument('-i', required = True, dest = 'ipaddress', help = 'target IPv4 address')
group.add_argument('-c', action = 'store_true', dest = 'common', help = 'scan only well-known ports (1-1023)')
group.add_argument('-r', type = int, nargs = 2, dest = 'range', help = 'specify range of ports to scan')
group.add_argument('-p', type = int, nargs = '+', dest = 'ports', help = 'specify ports to scan')
args = parser.parse_args()

try:
	if(args.common):
		scan_ports(1, 1024, args.ipaddress)

	if(args.range):
		start_port, end_port = args.range
		if(check_range(start_port, end_port) == 1):
			scan_ports(start_port, end_port, args.ipaddress)

	if(args.ports):
		for port in args.ports:
			if(port not in range(1, 65536)):
				continue
			with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
				sock.settimeout(1)
				result = sock.connect_ex((args.ipaddress, port))
				if (result == 0):
					service = get_service(port)
					print(f"[OPEN] {port} - {service}")
except:
	print("An exception occurred. Execution aborted.")
