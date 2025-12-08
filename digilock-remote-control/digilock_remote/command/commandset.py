from enum import Enum


class StrEnum(Enum):
    def __str__(self):
        return self.value


class Command_type(Enum):
    Enum = 1
    Numeric = 2
    Bool = 3
    Array = 4
    Graph = 5
    String = 6

class Access_control_enum(StrEnum):
    ReadOnly = "ReadOnly"
    ReadWrite = "ReadWrite"


class Analog_tab_enum(StrEnum):
    General = 'General'


class Autolock_display_active_trace_enum(StrEnum):
    Spectrum = 'Spectrum'
    Input = 'Input'


class Autolock_display_channel(StrEnum):
    Main_in = 'Main in'
    Aux_in = 'Aux in'


class Pid_output_enum(StrEnum):
    Main_out = 'Main out'
    Aux_out = 'Aux out'
    SC110_out = 'SC110 out'
    DCC_Iset = 'DCC Iset'
    DTC_Tset = 'DTC_Tset'
    AIO_1_out = 'AIO 1 out'
    AIO_2_out = 'AIO 2 out'

class PdhOutput_enum(StrEnum):
    Main_out = 'Main out'
    Aux_out = 'Aux out'
    SC110_out = 'SC110 out'

class PidInput_enum(StrEnum):
    Main_in = 'Main in'
    Aux_in = 'Aux in'
    PDH_out = 'PDH out'


class Scan_waveform_enum(StrEnum):
    Triangle = 'triangle'
    Sine = 'sine'
    Square = 'square'
    Ramp = 'ramp'
    Noise = 'noise'

class Scan_output_enum(StrEnum):
    Main_out = 'Main out'
    Aux_out = 'Aux out'
    SC110_out = 'SC110 out'
    AIO_1_out = 'AIO 1 out'
    AIO_2_out = 'AIO 2 out'
    PDH_out = 'PDH out'
    DCC_Iset = 'DCC Iset'


class Autolock_lock_mode_enum(StrEnum):
    Manual = 'Manual'
    SemiAuto = 'SemiAuto'
    FullAuto = 'FullAuto'


class Autolock_lock_strategy_enum(StrEnum):
    Standard = 'Standard'
    Advanced = 'Advanced'


class Input_channel_enum(StrEnum):
    Main_in = 'Main in'
    Aux_in = 'Aux in'
    PDH_out = 'PDH out'


class Dio_function_enum(StrEnum):
    LockStatus = 'LockStatus'
    ErrorSignal = 'ErrorSignal'


class Display_view_enum(StrEnum):
    Overview = 'Overview'
    Detailed = 'Detailed'


class Modulation_signal_enum(StrEnum):
    Sine = 'Sine'
    Square = 'Square'


class Filter_order_enum(StrEnum):
    Order1 = '1'
    Order2 = '2'
    Order3 = '3'
    Order4 = '4'


class Scanlock_button_enum(StrEnum):
    StartStop = 'StartStop'
    SingleShot = 'SingleShot'


class Response_sweep_scaling_enum(StrEnum):
    Linear = 'Linear'
    Logarithmic = 'Logarithmic'



class Scope_timescale_enum(StrEnum):
    ms1 = '1 ms'
    ms10 = '10 ms'
    ms100 = '100 ms'
    s1 = '1 s'



class Spectrum_freqscale_enum(StrEnum):
    Hz100 = '100 Hz'
    kHz1 = '1 kHz'
    kHz10 = '10 kHz'
    kHz100 = '100 kHz'


class Command():
    def __init__(self, name: str, command_type: Command_type, enum_type=None, queryable=False, settable=False):
        self.name = name
        self.type = command_type
        self.enum_type = enum_type
        self.queryable = queryable
        self.settable = settable


# command list
digilockUI_commands = [

    Command(name='access control', command_type=Command_type.Enum, enum_type=Access_control_enum, settable=True),
    Command(name='commandlist', command_type=Command_type.Array, queryable=True),
    Command(name='echo', command_type=Command_type.Bool, settable=True),
    Command(name='messages waiting', command_type=Command_type.Numeric, queryable=True),


    Command(name='analog:lock:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='analog:proportional', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='analog:sign', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='analog:slope', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='analog:tab', command_type=Command_type.Enum, enum_type=Analog_tab_enum, queryable=True,
            settable=True),


    Command(name='autolock:controller:analog', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:controller:pid1', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:controller:pid2', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:cursor:snap', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:cursor:track', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:display:active trace', command_type=Command_type.Enum,
            enum_type=Autolock_display_active_trace_enum, queryable=True, settable=True),
    Command(name='autolock:display:ch1:channel', command_type=Command_type.Enum, enum_type=Autolock_display_channel,
            queryable=True, settable=True),
    Command(name='autolock:display:ch1:mean', command_type=Command_type.Numeric, queryable=True),
    Command(name='autolock:display:ch1:overload', command_type=Command_type.Bool, queryable=True),
    Command(name='autolock:display:ch1:rms', command_type=Command_type.Numeric, queryable=True),
    Command(name='autolock:display:ch1:show', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:display:ch2:channel', command_type=Command_type.Enum, enum_type=Autolock_display_channel,
            queryable=True, settable=True),
    Command(name='autolock:display:ch2:mean', command_type=Command_type.Numeric, queryable=True),
    Command(name='autolock:display:ch2:overload', command_type=Command_type.Bool, queryable=True),
    Command(name='autolock:display:ch2:rms', command_type=Command_type.Numeric, queryable=True),
    Command(name='autolock:display:ch2:show', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:display:chx:channel', command_type=Command_type.Enum, enum_type=Autolock_display_channel,
            queryable=True, settable=True),
    Command(name='autolock:display:cursor index', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='autolock:display:graph', command_type=Command_type.Graph, queryable=True),
    Command(name='autolock:display:hold', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:input', command_type=Command_type.Enum, enum_type=Input_channel_enum, queryable=True,
            settable=True),
    Command(name='autolock:input:treataslipdh', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:lock:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:lock:hold', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:lock:mode', command_type=Command_type.Enum, enum_type=Autolock_lock_mode_enum,
            queryable=True, settable=True),
    Command(name='autolock:lock:strategy', command_type=Command_type.Enum, enum_type=Autolock_lock_strategy_enum,
            queryable=True, settable=True),
    Command(name='autolock:relock:amplitude', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='autolock:relock:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:relock:frequency', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='autolock:relock:output', command_type=Command_type.Enum, enum_type=Scan_output_enum, queryable=True,
            settable=True),
    Command(name='autolock:setpoint', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='autolock:smart:engage', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:smart:setpoint', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:spectrum', command_type=Command_type.Enum, enum_type=Autolock_display_channel,
            queryable=True, settable=True),
    Command(name='autolock:spectrum:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:tab', command_type=Command_type.Enum, enum_type=Analog_tab_enum, queryable=True,
            settable=True),
    Command(name='autolock:window:channel', command_type=Command_type.Enum, enum_type=Input_channel_enum,
            queryable=True, settable=True),
    Command(name='autolock:window:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='autolock:window:maxin', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='autolock:window:maxout', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='autolock:window:minin', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='autolock:window:minout', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='autolock:window:reset:delay', command_type=Command_type.Numeric, queryable=True, settable=True),


    Command(name='aux in:invert', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='aux in:low pass:bypass', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='aux in:low pass:frequency', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='aux in:low pass:order', command_type=Command_type.Enum, enum_type=Filter_order_enum, queryable=True,
            settable=True),


    Command(name='controller:tab', command_type=Command_type.Enum, enum_type=Analog_tab_enum, queryable=True,
            settable=True),


    Command(name='dio out:function', command_type=Command_type.Enum, enum_type=Dio_function_enum, queryable=True,
            settable=True),
    Command(name='dio out:manual state', command_type=Command_type.Bool, queryable=True, settable=True),


    Command(name='display:sampling', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='display:update rate', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='display:view', command_type=Command_type.Enum, enum_type=Display_view_enum, queryable=True,
            settable=True),

    Command(name='function:view', command_type=Command_type.Enum, enum_type=Display_view_enum, queryable=True,
            settable=True),


    Command(name='li/pdh:aio1outselection', command_type=Command_type.Enum, enum_type=Pid_output_enum, queryable=True,
            settable=True),
    Command(name='li/pdh:modulation:signal type', command_type=Command_type.Enum, enum_type=Modulation_signal_enum,
            queryable=True, settable=True),
    Command(name='li/pdh:tab', command_type=Command_type.Enum, enum_type=Analog_tab_enum, queryable=True,
            settable=True),


    Command(name='li:first filter notch', command_type=Command_type.Enum, enum_type=Filter_order_enum, queryable=True,
            settable=True),
    Command(name='li:input', command_type=Command_type.Enum, enum_type=Input_channel_enum, queryable=True,
            settable=True),
    Command(name='li:modulation:amplitude', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='li:modulation:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='li:modulation:frequency act', command_type=Command_type.Numeric, queryable=True),
    Command(name='li:modulation:frequency set', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='li:modulation:output', command_type=Command_type.Enum, enum_type=Scan_output_enum, queryable=True,
            settable=True),
    Command(name='li:offset', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='li:phase adjust', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='li:phase shift', command_type=Command_type.Numeric, queryable=True, settable=True),


    Command(name='main in:gain', command_type=Command_type.Enum, enum_type=Filter_order_enum, queryable=True,
            settable=True),
    Command(name='main in:high pass:bypass', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='main in:high pass:frequency', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='main in:high pass:order', command_type=Command_type.Enum, enum_type=Filter_order_enum, queryable=True,
            settable=True),
    Command(name='main in:input offset', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='main in:invert', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='main in:low pass:bypass', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='main in:low pass:frequency', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='main in:low pass:order', command_type=Command_type.Enum, enum_type=Filter_order_enum, queryable=True,
            settable=True),

    Command(name='offset:output', command_type=Command_type.Enum, enum_type=Pid_output_enum, queryable=True,
            settable=True),
    Command(name='offset:value', command_type=Command_type.Numeric, queryable=True, settable=True),


    Command(name='pdh:input', command_type=Command_type.Enum, enum_type=Input_channel_enum, queryable=True,
            settable=True),
    Command(name='pdh:modulation:amplitude', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pdh:modulation:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pdh:modulation:frequency set', command_type=Command_type.Enum, enum_type=Filter_order_enum,
            queryable=True, settable=True),
    Command(name='pdh:modulation:output', command_type=Command_type.Enum,
            enum_type=PdhOutput_enum, queryable=True, settable=True),
    Command(name='pdh:offset', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pdh:phase adjust', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pdh:phase shift', command_type=Command_type.Numeric, queryable=True, settable=True),

    Command(name='pid1:differential', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:gain', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:hold:state', command_type=Command_type.Bool, queryable=True),
    Command(name='pid1:input', command_type=Command_type.Enum, enum_type=Input_channel_enum, queryable=True,
            settable=True),
    Command(name='pid1:integral', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:integral:cutoff:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:integral:cutoff:frequency', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:limit enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:limit:max', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:limit:min', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:lock:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:lock:hold', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:lock:state', command_type=Command_type.Bool, queryable=True),
    Command(name='pid1:output', command_type=Command_type.Enum, enum_type=Pid_output_enum, queryable=True,
            settable=True),
    Command(name='pid1:proportional', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:relock:amplitude', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:relock:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:relock:frequency', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:relock:output', command_type=Command_type.Enum, enum_type=Scan_output_enum, queryable=True,
            settable=True),
    Command(name='pid1:setpoint', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:sign', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:slope', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:regulating state', command_type=Command_type.Bool, queryable=True),
    Command(name='pid1:tab', command_type=Command_type.Enum, enum_type=Analog_tab_enum, queryable=True, settable=True),
    Command(name='pid1:turnoff reset:autolock', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:turnoff reset:manual', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:window:channel', command_type=Command_type.Enum, enum_type=Input_channel_enum, queryable=True,
            settable=True),
    Command(name='pid1:window:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:window:maxin', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:window:maxout', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:window:minin', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:window:minout', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:window:reset:delay', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid1:window:reset:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid1:window:reset:rate', command_type=Command_type.Numeric, queryable=True, settable=True),

    Command(name='pid2:differential', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:gain', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:hold:state', command_type=Command_type.Bool, queryable=True),
    Command(name='pid2:input', command_type=Command_type.Enum,
           enum_type=PidInput_enum, queryable=True, settable=True),
    Command(name='pid2:integral', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:integral:cutoff:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:integral:cutoff:frequency', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:limit enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:limit:max', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:limit:min', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:lock:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:lock:hold', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:lock:state', command_type=Command_type.Bool, queryable=True),
    Command(name='pid2:output', command_type=Command_type.Enum, enum_type=Pid_output_enum, queryable=True,
            settable=True),
    Command(name='pid2:proportional', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:relock:amplitude', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:relock:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:relock:frequency', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:relock:output', command_type=Command_type.Enum, enum_type=Scan_output_enum, queryable=True,
            settable=True),
    Command(name='pid2:setpoint', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:sign', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:slope', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:regulating state', command_type=Command_type.Bool, queryable=True),
    Command(name='pid2:tab', command_type=Command_type.Enum, enum_type=Analog_tab_enum, queryable=True, settable=True),
    Command(name='pid2:turnoff reset:autolock', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:turnoff reset:manual', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:window:channel', command_type=Command_type.Enum, enum_type=Input_channel_enum, queryable=True,
            settable=True),
    Command(name='pid2:window:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:window:maxin', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:window:maxout', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:window:minin', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:window:minout', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:window:reset:delay', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='pid2:window:reset:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='pid2:window:reset:rate', command_type=Command_type.Numeric, queryable=True, settable=True),



    Command(name='pid:scanlockbutton', command_type=Command_type.Enum, enum_type=Scanlock_button_enum, queryable=True,
            settable=True),


    Command(name='program:disable popup windows', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='program:exit', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='program:sample when hidden', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='program:status bar', command_type=Command_type.Numeric, queryable=True),
    Command(name='program:system message', command_type=Command_type.String, queryable=True, settable=True),


    Command(name='response:graph', command_type=Command_type.Graph, queryable=True, settable=True),
    Command(name='response:input', command_type=Command_type.Enum, enum_type=Input_channel_enum, queryable=True,
            settable=True),
    Command(name='response:modulation:amplitude', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='response:modulation:input:overload', command_type=Command_type.Bool, queryable=True),
    Command(name='response:modulation:output', command_type=Command_type.Enum, enum_type=Scan_output_enum,
            queryable=True, settable=True),
    Command(name='response:modulation:output:overload', command_type=Command_type.Bool, queryable=True),
    Command(name='response:show:reference', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='response:show:time signal', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='response:start', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='response:sweep:averaging', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='response:sweep:samples', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='response:sweep:scaling', command_type=Command_type.Enum, enum_type=Response_sweep_scaling_enum,
            queryable=True, settable=True),
    Command(name='response:sweep:start', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='response:sweep:stop', command_type=Command_type.Numeric, queryable=True, settable=True),


    Command(name='scan:amplitude', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='scan:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='scan:frequency', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='scan:output', command_type=Command_type.Enum, enum_type=Scan_output_enum, queryable=True,
            settable=True),
    Command(name='scan:signal type', command_type=Command_type.Enum, enum_type=Scan_waveform_enum, queryable=True,
            settable=True),


    Command(name='scope:average:number', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='scope:ch1:average:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='scope:ch1:channel', command_type=Command_type.Enum, enum_type=Input_channel_enum, queryable=True,
            settable=True),
    Command(name='scope:ch1:mean', command_type=Command_type.Numeric, queryable=True),
    Command(name='scope:ch1:overload', command_type=Command_type.Bool, queryable=True),
    Command(name='scope:ch1:rms', command_type=Command_type.Numeric, queryable=True),
    Command(name='scope:ch1:show', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='scope:ch1:smooth:enable', command_type=Command_type.Bool, queryable=True, settable=True),

    Command(name='scope:graph', command_type=Command_type.Graph, queryable=True),
    Command(name='scope:smooth:number', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='scope:timescale', command_type=Command_type.Enum, enum_type=Scope_timescale_enum, queryable=True,
            settable=True),
    Command(name='scope:xymode', command_type=Command_type.Bool, queryable=True, settable=True),


    Command(name='spectrum:average:number', command_type=Command_type.Numeric, queryable=True, settable=True),
    Command(name='spectrum:ch1:average:enable', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='spectrum:ch1:channel', command_type=Command_type.Enum, enum_type=Input_channel_enum, queryable=True,
            settable=True),
    Command(name='spectrum:ch1:mean', command_type=Command_type.Numeric, queryable=True),
    Command(name='spectrum:ch1:overload', command_type=Command_type.Bool, queryable=True),
    Command(name='spectrum:ch1:rms', command_type=Command_type.Numeric, queryable=True),
    Command(name='spectrum:ch1:show', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='spectrum:ch1:show dc', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='spectrum:ch1:smooth:enable', command_type=Command_type.Bool, queryable=True, settable=True),

    Command(name='spectrum:frequency scale', command_type=Command_type.Enum, enum_type=Spectrum_freqscale_enum,
            queryable=True, settable=True),
    Command(name='spectrum:graph', command_type=Command_type.Graph, queryable=True),
    Command(name='spectrum:smooth:number', command_type=Command_type.Numeric, queryable=True, settable=True),


    Command(name='visibility:li/pdh', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='visibility:lock', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='visibility:offset', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='visibility:pid', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='visibility:response', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='visibility:scan', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='visibility:settings', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='visibility:simulation', command_type=Command_type.Bool, queryable=True, settable=True),
    Command(name='visibility:system', command_type=Command_type.Bool, queryable=True, settable=True),
]