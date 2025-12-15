import subprocess
import time
import os

def clear_screen():
    # Clears the terminal screen for a clean look
    os.system('cls' if os.name == 'nt' else 'clear')

def scan_wifi():
    try:
        # Run the scan command
        result = subprocess.run(
            ["netsh", "wlan", "show", "network"], 
            capture_output=True, text=True, encoding='utf-8', errors='ignore'
        )
        
        if result.returncode != 0:
            return None # Scan failed

        # Process the output
        lines = result.stdout.split('\n')
        networks = []
        
        for line in lines:
            if "SSID" in line and ":" in line:
                parts = line.split(":")
                if len(parts) > 1:
                    wifi_name = parts[1].strip()
                    if wifi_name:
                        networks.append(wifi_name)
        return networks

    except:
        return []

if __name__ == "__main__":
    print("\033[1;36m[*] STARTING LIVE WIFI MONITOR... (Press Ctrl+C to Stop)\033[0m")
    time.sleep(1)

    try:
        while True:
            wifi_list = scan_wifi()
            clear_screen()
            
            print("\n\033[1;36m=== LIVE WIFI RADAR ===\033[0m")
            
            if wifi_list is None:
                 print("\033[1;31m[!] Error scanning. Check Permissions.\033[0m")
            elif not wifi_list:
                print("\033[1;31m[!] No networks found. (Windows cache might be empty)\033[0m")
            else:
                print(f"\033[1;32m[+] FOUND {len(wifi_list)} NETWORKS NEARBY:\033[0m")
                print("\033[1;30m" + "="*40 + "\033[0m")
                
                for index, wifi in enumerate(wifi_list):
                    # Highlight 'MY NETWORK' or currently connected one could be tricky, 
                    # so we just list them all.
                    print(f"\033[1;33m[{index + 1:02d}]\033[0m  {wifi}")
            
            print("\033[1;30m" + "="*40 + "\033[0m")
            print("\033[1;34m[i] Scanning again in 3 seconds...\033[0m")
            
            # Wait 3 seconds before next scan
            time.sleep(3)
            
    except KeyboardInterrupt:
        print("\n\033[1;31m[*] STOPPING MONITOR.\033[0m")