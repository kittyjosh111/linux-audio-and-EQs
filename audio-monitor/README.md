# audio-monitor

This script detects the currently active audio output and retrieves its audio format and sample rate. It first checks ALSA for active playback streams and reads the hardware parameters directly from ```/proc/asound```. If no active ALSA playback is found, it falls back to PipeWire and inspects the default audio sink using ```wpctl``` and ```pw-dump```. ```FORCE_PW``` can be set to ```1``` to force the displaying of PipeWire details instead of ALSA. 

Without arguments, the script displays a simple summary of the current playback format and sample rate. Examples of the echo output include ```S32_LE / 192kHz``` for a 32-bit 192kHz track, or ```no playback``` if nothing is playing. Passing the `-v` argument will display more detailed audio details including hardware names or software channel volume.

## installation

1. Copy ```audio-monitor``` to ```~/.local/bin```. Give it executable perms via ```chmod +x audio-monitor```.
2. Optionally, copy ```audio-mon.3s.sh``` to ```~/.config/argos/``` if you use Argos. Give it executable perms.