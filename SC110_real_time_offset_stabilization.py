import time
from digilock_remote import Digilock_UI
from command import PdhOutput_enum
from command import PidInput_enum
from command import Pid_output_enum


class PDH_PID2_Controller:
    def __init__(self, ip="10.66.192.200"):
        self.dui = Digilock_UI(ip, 60002)
        self.lock_interval = 1.0            # lock duration time (seconds)
        self.unlock_interval = 1.0          # Unlock duration (seconds)
        self.sample_duration = 0.50        # sampling time:50ms
        self.sample_interval = 0.005        # sampling frequency: 5ms(10 points)

    def configure(self):
        """Configure PDH and PID2 parameters"""
        try:
            # PDH modulation configuration
            self.dui.set_enum("pdh:modulation:output", PdhOutput_enum.Aux_out)
            self.dui.set_numeric("pdh:modulation:frequency set", 12.5)  # 12.5 MHz
            self.dui.set_numeric("pdh:modulation:amplitude", 1.5)       # 1.5 Vpp
            self.dui.set_bool("pdh:modulation:enable", True)
            print("PDH modulation enabled.")

            # PID2 configuration
            self.dui.set_enum("pid2:input", PidInput_enum.PDH_out)
            self.dui.set_enum("pid2:output", Pid_output_enum.Main_out)

            print("System configuration completed.")
            return True
        except Exception as e:
            print(f"Configuration failed: {str(e)}")
            return False

    def _read_average_offset_before_unlock(self):
        """
        before closing PID2，collect offset in self.sample_duration
        return: average offset value（float）
        """
        offset_samples = []
        start_time = time.time()

        # collection
        while time.time() - start_time < self.sample_duration:
            try:
                offset = self.dui.query_numeric("offset:value")
                offset_samples.append(offset)
            except Exception as e:
                print(f"Failed to read offset during sampling: {e}")
                #  break or continue
            time.sleep(self.sample_interval)  # frequency control

        if offset_samples:
            avg_offset = sum(offset_samples) / len(offset_samples)
            print(f"Collected {len(offset_samples)} samples, average offset = {avg_offset:.6f}")
            return avg_offset
        else:
            print(" No offset samples collected, using 0.0")
            return 0.0

    def cleanup(self):
        """Safely shut down"""
        print("Shutting down...")
        try:
            self.dui.set_bool("pid2:lock:enable", False)
        except:
            pass
        self.dui.close()
        print("Connection closed.")

    def _set_hold_value_and_unlock(self, hold_value):
        """
        set PID2 output then close locking
        """
        try:
            self.dui.set_numeric("PID2:output:value", hold_value)
            print(f"Set PID2:output:value = {hold_value:.6f} V")
            #time.sleep(0.01)  # ensure writing
        except Exception as e:
            print(f" Failed to set output value: {e}")
            self.dui.set_bool("pid2:lock:enable", False)

    def run_cycle(self, cycles=10):
        try:
            for i in range(cycles):
                print(f"\n=== Cycle {i + 1}/{cycles} ===")

                print(f"[{time.ctime()}] Enabling PID2 lock...")
                self.dui.set_bool("pid2:lock:enable", True)
                time.sleep(self.lock_interval - self.sample_duration)

                # collet samples
                avg_offset = self._read_average_offset_before_unlock()

                #unlock
                print(f"[{time.ctime()}] Releasing PID2 lock with hold value...")
                self._set_hold_value_and_unlock(hold_value=avg_offset)

                self.dui.set_bool("pid2:lock:enable", False)
                time.sleep(self.unlock_interval)

            return True
        except Exception as e:
            print(f"Error during execution: {str(e)}")
            return False
        finally:
            self.cleanup()



if __name__ == "__main__":
    controller = PDH_PID2_Controller(ip="10.66.192.200")

    if controller.configure():

        controller.run_cycle(cycles=10)
        print("\nExperiment completed.")