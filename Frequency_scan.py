import sys
import time
import numpy as np
import matplotlib.pyplot as plt

#import
try:
    from digilock_remote import Digilock_UI
    from digilock_remote.command import Scan_waveform_enum, Scan_output_enum

    print("Successfully using digilock_remote package to import")
except ImportError:
    print("error: try directly importing modules")
    import sys

    sys.path.append('.')

    try:
        from digilock_UI import Digilock_UI
        from command import Scan_waveform_enum, Scan_output_enum

    except ImportError as e:
        print(f"import fails: {e}")
        sys.exit(1)

#This ip is for current lab computer
###Find port number in digilock software to control different PID
def test_scan(ip="10.66.192.200", port=60002):
    """Test Scan"""
    try:
        # Connect to device
        print(f"Connecting to Digilock 110 ({ip}:{port})...")
        dui = Digilock_UI(ip, port)

        print("Connect Status: Success")

        # Ensure enum classes are available
        print(f"Available waveforms: {[e.value for e in Scan_waveform_enum]}")
        print(f"Available output channels: {[e.value for e in Scan_output_enum]}")

        ### Set scan parameters
        dui.set_enum("scan:signal type", Scan_waveform_enum.Triangle)
        dui.set_numeric("scan:frequency", 1000.0)
        dui.set_numeric("scan:amplitude", 1.5)
        dui.set_enum("scan:output", Scan_output_enum.Main_out)
        dui.set_numeric("scan:symmetry", 50.0)
        dui.set_numeric("offset:value", 0.2)

        print("\nScan parameters:")
        print(f"Waveform: {dui.query_enum('scan:signal type')}")
        print(f"Frequency: {dui.query_numeric('scan:frequency')} Hz")
        print(f"Amplitude: {dui.query_numeric('scan:amplitude')} Vpp")
        print(f"Output: {dui.query_enum('scan:output')}")

        # Start scan
        print("\nStarting scan...")
        dui.start_scan()
        print(f"Scan status: {'Running' if dui.get_scan_status() else 'Stopped'}")

        # Run scan for a period
        print("Scan in progress...")
        for i in range(5):
            print(f"{5 - i} seconds until stop...")
            ### Define scan time
            time.sleep(1)

        # Stop scan
        print("\nStopping scan...")
        dui.stop_scan()
        print(f"Scan status: {'Running' if dui.get_scan_status() else 'Stopped'}")

        return True

    except Exception as e:
        print(f"Test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        # Ensure connection is closed
        if 'dui' in locals():
            dui.close()
            print("Connection closed")


def main():
    print("=== Digilock 110 Scan ===")

    ip = "10.66.192.200"
    port = 60002

    if len(sys.argv) > 1:
        ip = sys.argv[1]
    if len(sys.argv) > 2:
        port = int(sys.argv[2])

    success = test_scan(ip, port)

    if success:
        print("\nTest finished successfully")


if __name__ == "__main__":
    main()