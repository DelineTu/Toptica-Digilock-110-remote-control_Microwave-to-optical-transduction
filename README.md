# Toptica-Digilock-110-remote-control-for-quantum-transduction

This project provides a full remote-control interface for the TOPTICA Digilock 110, enabling complete configuration, live monitoring, and fast actuation over USB with **a latency of ~10 ms**. It is designed for quantum transduction experiments and other applications that require high-speed, high-stability laser frequency locking.

The codebase additionally provides:

- A custom **PID locking sequence** optimized for single-photon detection in the unlock regime
- A **sample-to-hold stabilization mode** that keeps the cavity stable for >3 minutes without closed-loop locking

These modules enable both high-bandwidth active locking and controlled unlocked operation within a unified, programmable control architecture.

## digilock_remote-locking_Code Usage Introduction

------

### **Contents of the "digilock_remote-locking" Folder:**

```Python#
 E:
└─digilock_remote-master
    ├─assets
    │      Digilock_Control.jpg           # Control schematic diagram
    │      Toptica_Electronics_DigiLock-03.jpg
    │      
    └─digilock_remote
        │  setup.py                      
        │  __init__.py                    
        │  
        ├─command
        │  │  commandset.py               # Defines all callable commands and parameters used by the current device
        │          
        ├─digilock_UI
        │      digilock_UI.py              
        │      __init__.py
        │  
        │  Frequency_Scan.py              # Sets output waveform and performs a frequency scan over time
        │  LICENSE                        
        │  PID2_locking_time_sequence.py           # Alternates between locking and unlocking PID2
        │  PID1+PID2_locking_time_sequence.py      # Alternates between locking and unlocking PID1 and PID2
        │  PID2_Time_Control_With_SC110_real_time_offset_stabilization.py  # Alternates PID2 lock/unlock + collects PDH values to calculate average, then updates offset to the average at the end of lock phase
        │  PDH_parameter_set_value.py               # Adjusts PDH control parameters
        │  README.md                       
        │  Test.ipynb                     
        │  test_command.py               
        │  test_commandset.py             # Unit test for commandset functionality
        │  test_DigilockUI.py             # Unit test for Digilock UI functionality
```

### **Module Usage:**

Most functionalities can be used by directly running these modules with parameter adjustments.

####  **Comments with ### in the code are adjustable parameters.**

To implement new features, refer to Step 3 in the next part.

### **General Procedure:**

#### **Step 1: Environment Setup**

```
#build wheel：
cd digilock-remote-control
python setup.py bdist_wheel
```

#### **Step 2: Select the Correct COM Port in the DigiLock Interface/Build your USB connection for lower latency**

```
dui = Digilock_UI(ip, port)
```

#### **Step 3: Define Parameters**

Example:

```
# Look up the =command in the commandset file
Command(name='scan:amplitude', command_type=Command_type.Numeric, queryable=True, settable=True)

# Set parameters and port on the dui object
dui.set_numeric("scan:amplitude", 1.5)
```

The `Command_type` enum defines the data type of each command:

```
class Command_type(Enum):
    Enum   = 1    # String-based enumerated value
    Numeric = 2   
    Bool   = 3    
    Array  = 4    
    Graph  = 5    
    String = 6    
```

Available Output Ports:

```
class Pid_output_enum(StrEnum):
    Main_out = 'Main out'
    Aux_out = 'Aux out'
    SC110_out = 'SC110 out'
    DCC_Iset = 'DCC Iset'
    DTC_Tset = 'DTC_Tset'
    AIO_1_out = 'AIO 1 out'
    AIO_2_out = 'AIO 2 out'
```

```
dui.set_enum("pid:output", Pid_output_enum.Aux_out)
```

#### **Step 4: Define the Main Function and Execute Commands, Including Locking Time Sequence and Offset Feedback**



