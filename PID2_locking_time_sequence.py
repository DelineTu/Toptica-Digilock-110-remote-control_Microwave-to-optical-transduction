import time
from digilock_remote import Digilock_UI
from command import PdhOutput_enum
from command import PidInput_enum
from command import Pid_output_enum


class PDH_PID2_Controller:
    def __init__(self, ip="10.66.192.200"):
        ###Find port number in digilock software to control different PID
        self.dui = Digilock_UI(ip, 60001)
        ###lock/unlock time setting
        self.lock_interval = 1.0  # Lock duration (seconds)
        self.unlock_interval = 1.0  # Unlock duration (seconds)

    def configure(self):
        """Configure PDH and PID2 parameters"""
        try:
            # PDH configuration (Main Out) (continuously operated)
            self.dui.set_enum("pdh:modulation:output", PdhOutput_enum.Aux_out)
            self.dui.set_numeric("pdh:modulation:frequency set", 12.5)  # 12.5MHz
            self.dui.set_numeric("pdh:modulation:amplitude", 1.5)  # 1.5Vpp
            self.dui.set_bool("pdh:modulation:enable", True)

            # PID2 configuration (Aux Out)
            ### input/output port setting
            self.dui.set_enum("pid2:input", PidInput_enum.PDH_out)
            self.dui.set_enum("pid2:output", Pid_output_enum.Main_out)

            print("System configuration completed")
            return True
        except Exception as e:
            print(f"Configuration failed: {str(e)}")
            return False

    def run_cycle(self, cycles=20):
        """Execute PID2 cyclic control"""
        try:
            for i in range(cycles):
                print(f"\n=== Cycle {i + 1}/{cycles} ===")

                # Enable PID2 lock
                print(f"[{time.ctime()}] Enabling PID2 lock...")
                self.dui.set_bool("pid2:lock:enable", True)
                time.sleep(self.lock_interval)

                # Disable PID2 lock
                print(f"[{time.ctime()}] Releasing PID2 lock...")
                self.dui.set_bool("pid2:lock:enable", False)
                time.sleep(self.unlock_interval)

            return True
        except Exception as e:
            print(f"Error during execution: {str(e)}")
            return False
        finally:
            self.cleanup()

    def cleanup(self):
        """Safely shut down"""
        self.dui.set_bool("pid2:lock:enable", False)
        self.dui.close()


if __name__ == "__main__":
    controller = PDH_PID2_Controller()

    if controller.configure():
        print("\nStarting PDH continuous operation + PID2 cyclic control...")
        controller.run_cycle(cycles=10)
        print("\nExperiment completed")