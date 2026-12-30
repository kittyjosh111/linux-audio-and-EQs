# pw-dac-rate

Although I know that we can tell PipeWire to use higher rates through configs in ```~/.config/pipewire/pipewire.conf.d/```, I wanted to try making a config-less setup. 

This script automatically detects the supported sample rates of ALL connected ALSA sound cards and updates PipeWire's ```clock.allowed-rates``` setting via ```pw-metadata``` to support them. As a result, tracks with higher rates can be played without resampling without having to write and drop in a config file.

Upon plugging in or out USB DACs, this script will automatically find all remaining supported rates and update PipeWire's ```clock.allowed-rates``` by itself.

## installation

1. Copy ```pw-dac-rate.py``` to ```~/.local/bin```. Give it executable perms via ```chmod +x pw-dac-rate.py```.
2. Optionally, copy ```pw-dac-rate.service``` to ```~/.config/systemd/user/```. Enable and start it with ```systemctl --user enable --now pw-dac-rate.service```.