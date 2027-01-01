import subprocess
import sys
import webbrowser
from pathlib import Path

BASE = Path(__file__).parent

def check_idprobe():
    print("[*] Probing device via idprobe (no-VPN mode)...")
    res = subprocess.run(["idprobe", "--check"], capture_output=True, text=True)
    if res.returncode == 0:
        print("[+] Device reachable directly without VPN.")
    else:
        print("[-] idprobe unavailable or device locked; ensure Developer Mode is ON.")

def trigger_jit(bundle_id: str):
    print(f"[*] Launching {bundle_id} with StikDebug JIT...")
    # Matches StikDebug / BariStore URL scheme hook
    webbrowser.open(f"stikdebug://enable-jit?bundle-id={bundle_id}")

def open_map():
    map_file = (BASE / "map.html").resolve()
    print(f"[*] Opening OpenStreetMap + Valhalla + Photon map...")
    webbrowser.open(f"file://{map_file}")

def main():
    print("=== Ahmad SideInstaller (a-Shell mini) ===")
    print("1) Probe device (idprobe / idevice)")
    print("2) Launch app with StikDebug JIT")
    print("3) Open OSM + Valhalla + Photon Map")
    print("4) Show ElleKit (BSD 3-Clause) Tweak Hook Notice")
    choice = input("Select [1-4]: ").strip()

    if choice == "1":
        check_idprobe()
    elif choice == "2":
        bid = input("Enter Bundle ID: ").strip()
        trigger_jit(bid)
    elif choice == "3":
        open_map()
    elif choice == "4":
        print("ElleKit (BSD 3-Clause) hooks target Objective-C/C/Swift symbols during IPA repackaging.")
    else:
        print("Exiting.")

if __name__ == "__main__":
    main()
