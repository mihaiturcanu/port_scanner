# About the project
The objective of this project is to build a simple port scanner as part of a
bigger objective, which is to build my own cybersecurity tools in order to
understand them better.

To build the tool, I used the <code>argparse</code>, <code>socket</code> and <code>concurrent.futures</code> libraries.

Currently, the port scanner has the following features:
1. Can scan well-known **TCP** ports (1-1023)
2. Can scan a range of ports or specific ports
3. Shows open ports and services associated to those ports
4. Scans multiple ports in parallel

## How to use the tool
Clone the repository:
```
git clone URL_to_repo
```
Enter the cloned repo
```
cd path/to/repo
```
To get help and see all available options:
```
python3 port_scanner.py -h
```

## Potential improvements
The project can be improved by:
1. Adding UDP port scanning
2. Identifying the service associated to a port number (at least for well-known ports) - **added on 27.12.2026**
3. Adding an option to customise the connection timeout for the socket (current default: 1 second) - **added on 27.12.2026**

## Disclaimer
Use this tool to run scans **only on infrastructure you own OR have the permission to do port scans**.
