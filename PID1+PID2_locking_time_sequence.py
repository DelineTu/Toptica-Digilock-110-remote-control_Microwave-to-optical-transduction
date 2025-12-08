import time
from digilock_remote import Digilock_UI
from command import PdhOutput_enum
from command import PidInput_enum
from command import Pid_output_enum


class PDH_PID1_PID2_Controller:
    def __init__(self, ip="10.66.192.200"):
        ###Find port number in digilock software to control different PID
        self.dui = Digilock_UI(ip, 60002)
        ###lock/unlock time setting
        self.on_duration = 1.0
        self.off_duration = 1.0
    def configure(self):
        """Configure PDH, PID1, and PID2 parameters"""
        try:
            ### PDH modulation output configuration
            self.dui.set_enum("pdh:modulation:output", PdhOutput_enum.Aux_out)
            self.dui.set_numeric("pdh:modulation:frequency set", 12.5)  # 12.5 MHz
            self.dui.set_numeric("pdh:modulation:amplitude", 1.45)      # 1.45 Vpp
            self.dui.set_bool("pdh:modulation:enable", True)
            print("PDH modulation enabled")

            ### PID1
            # self.dui.set_enum("pid1:input", PidInput_enum.Main_in)
            self.dui.set_enum("pid1:output", Pid_output_enum.Main_out)
            print("PID1 configured")

            ### PID2
            self.dui.set_enum("pid2:input", PidInput_enum.PDH_out)
            self.dui.set_enum("pid2:output", Pid_output_enum.Aux_out)
            print("PID2 configured")

            return True
        except Exception as e:
            print(f"Configuration failed: {str(e)}")
            return False

    def run_alternating_cycle(self, cycles=10):
        try:
            for i in range(cycles):
                print(f"\n=== Alternating Cycle {i + 1}/{cycles} ===")

                # PID1: ON
                print(f"[{time.ctime()}] Enabling PID1 lock...")
                self.dui.set_bool("pid1:lock:enable", True)
                time.sleep(self.on_duration)

                # PID1: OFF
                print(f"[{time.ctime()}] Disabling PID1 lock...")
                self.dui.set_bool("pid1:lock:enable", False)
                time.sleep(self.off_duration)

                # PID2: ON
                print(f"[{time.ctime()}] Enabling PID2 lock...")
                self.dui.set_bool("pid2:lock:enable", True)
                time.sleep(self.on_duration)

                # PID2: OFF
                print(f"[{time.ctime()}] Disabling PID2 lock...")
                self.dui.set_bool("pid2:lock:enable", False)
                time.sleep(self.off_duration)

            print("\n Alternating control completed.")
            return True

        except Exception as e:
            print(f"Error during execution: {str(e)}")
            return False

        finally:
            self.cleanup()

    def cleanup(self):
        """Safely disable both PID1 and PID2 and close connection"""
        print("Shutting down: Disabling PID1 and PID2...")
        try:
            self.dui.set_bool("pid1:lock:enable", False)
            self.dui.set_bool("pid2:lock:enable", False)
        except:
            pass
        self.dui.close()
        print("Connection closed.")


if __name__ == "__main__":
    controller = PDH_PID1_PID2_Controller(ip="10.66.192.200")

    if controller.configure():
        print("\n Starting alternating PID1 and PID2 control...")
        controller.run_alternating_cycle(cycles=5)
        print("\n Experiment completed successfully.")