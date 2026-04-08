#!/usr/bin/python3

import os
import json
import urllib.request
import colorama
import ipaddress
import subprocess

colorama.init(autoreset=True)

os.system("clear")

print(colorama.Fore.CYAN + """
  _____                _      ___       _   
 /__   \\_ __ __ _  ___| | __ /___\\_   _| |_ 
   / /\\/ '__/ _` |/ __| |/ ///  // | | | __|
  / /  | | | (_| | (__|   </ \\_//| |_| | |_ 
  \\/   |_|  \\__,_|\\___|_|\\_\\___/  \\__,_|\\__|                                           
     IP Tracker + WiFi Scanner 🔥
""")

# ----------- FUNCTIONS -----------

def track_ip():
    ip = input(colorama.Fore.YELLOW + "Enter IP (or press Enter for your IP): ").strip()

    if ip == "":
        url = "http://ip-api.com/json/"
    else:
        try:
            ip_obj = ipaddress.ip_address(ip)
            if ip_obj.is_private:
                print(colorama.Fore.RED + "[-] Private IP! Use WiFi Scanner instead.\n")
                return
        except ValueError:
            print(colorama.Fore.RED + "[-] Invalid IP format!\n")
            return

        url = f"http://ip-api.com/json/{ip}"

    try:
        print(colorama.Fore.BLUE + "\n[+] Fetching data...\n")
        response = urllib.request.urlopen(url, timeout=5)
        data = json.loads(response.read().decode())

        if data.get('status') != 'success':
            print(colorama.Fore.RED + "[-] Failed to fetch data!\n")
            return

        print(colorama.Fore.GREEN + "------------------------------------\n")

        print(" IP           :", data.get('query'))
        print(" City         :", data.get('city'))
        print(" Region       :", data.get('regionName'))
        print(" Country      :", data.get('country'))
        print(" ISP          :", data.get('isp'))
        print(" Org          :", data.get('org'))

        lat = data.get('lat')
        lon = data.get('lon')
        if lat and lon:
            print(" Map          : https://www.google.com/maps?q={},{}".format(lat, lon))

        print(colorama.Fore.GREEN + "\n------------------------------------\n")

    except Exception as e:
        print(colorama.Fore.RED + f"[!] Error: {e}")


def scan_wifi():
    print(colorama.Fore.BLUE + "\n[+] Scanning WiFi network...\n")

    try:
        # Get your network range automatically
        ip = subprocess.getoutput("hostname -I").split()[0]
        base_ip = ".".join(ip.split(".")[:3]) + ".0/24"

        print(colorama.Fore.YELLOW + f"[+] Network Range: {base_ip}\n")

        # Run nmap
        result = subprocess.getoutput(f"nmap -sn {base_ip}")

        print(colorama.Fore.GREEN + result)

    except Exception as e:
        print(colorama.Fore.RED + f"[!] Error: {e}")


# ----------- MENU -----------

while True:
    print(colorama.Fore.CYAN + """
1. Track Public IP 🌍
2. Scan WiFi Devices 📡
3. Exit
""")

    choice = input(colorama.Fore.YELLOW + "Select option: ")

    if choice == "1":
        track_ip()
    elif choice == "2":
        scan_wifi()
    elif choice == "3":
        print(colorama.Fore.CYAN + "Goodbye 👋")
        break
    else:
        print(colorama.Fore.RED + "Invalid choice!\n")
