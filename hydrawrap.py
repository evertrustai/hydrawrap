#!/usr/bin/env python3

import argparse
import os

def build_command(args):
    service = args.service
    ip = args.ip
    userlist = args.userlist
    passlist = args.passlist
    extra = args.extra or ""
    
    command = f"hydra -L {userlist} -P {passlist} {ip} {service} {extra}"
    return command

def main():
    parser = argparse.ArgumentParser(description='Hydra Command Wrapper Tool')
    parser.add_argument('--service', required=True, help='Service to brute force (e.g. ssh, ftp, http-post-form)')
    parser.add_argument('--ip', required=True, help='Target IP address or hostname')
    parser.add_argument('--userlist', required=True, help='Path to username list')
    parser.add_argument('--passlist', required=True, help='Path to password list')
    parser.add_argument('--extra', help='Extra Hydra options (optional)')
    parser.add_argument('--save', help='Save command to file instead of executing')

    args = parser.parse_args()
    command = build_command(args)

    if args.save:
        with open(args.save, 'w') as f:
            f.write(command + "\n")
        print(f"[+] Command saved to {args.save}")
    else:
        print(f"[+] Executing: {command}")
        os.system(command)

if __name__ == "__main__":
    main()
