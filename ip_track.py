import os
import sys
import json
import urllib.request

# Colors
R = "\033[31m" # Red
G = "\033[32m" # Green
C = "\033[36m" # Cyan
Y = "\033[33m" # Yellow
W = "\033[0m"  # White

def banner():
    os.system("clear")
    print(f"{R}")
    print("╔════════════════════════════════════╗")
    print("║      TATIYA IP TRACKER v1.0        ║")
    print("║      Track Location & ISP Info     ║")
    print("╚════════════════════════════════════╝")
    print(f"{W}")

def track_ip(ip):
    # Free API to get location
    url = "http://ip-api.com/json/" + ip
    try:
        response = urllib.request.urlopen(url)
        data = json.load(response)
        
        if data['status'] == 'fail':
            print(f"\n{R}[!] Invalid IP Address{W}")
            return

        print(f"\n{Y}[*] Fetching Data for: {W}{ip}")
        print(f"{G}--------------------------------------{W}")
        print(f" {C}ISP:{W}      {data.get('isp')}")
        print(f" {C}City:{W}     {data.get('city')}")
        print(f" {C}Region:{W}   {data.get('regionName')}")
        print(f" {C}Country:{W}  {data.get('country')}")
        print(f" {C}Zip:{W}      {data.get('zip')}")
        print(f" {C}Lat/Lon:{W}  {data.get('lat')}, {data.get('lon')}")
        print(f"{G}--------------------------------------{W}")
        
        # Google Maps Link
        print(f"\n{Y}[Google Maps]:{W} https://www.google.com/maps/place/{data.get('lat')},{data.get('lon')}")

    except Exception as e:
        print(f"{R}[!] Error: {e}{W}")

if __name__ == "__main__":
    banner()
    target = input(f"\n{C}[?] Enter IP Address to Track: {W}")
    track_ip(target)

