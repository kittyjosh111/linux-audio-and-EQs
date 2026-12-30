# Linux Audio and EQs
Collection of linux audio scripts and EQ presets that I use with my headphones/IEMs on Linux.

APO EQ text files for various headphones/iems are provided in ```EQs/```. My favorite sound profile seems to be warm-neutral, with a focus on mids/vocals. Examples of devices I enjoy without EQ include the Tanchjim Nora or Sennheiser HD6XX. Of course, sound is objective so while these are EQs that I have enjoyed, your mileage with them will vary.

The following folders contain bash or python scripts that I have found somewhat useful for maintaining a HiFi setup on linux. Many of them include [Argos](https://github.com/p-e-w/argos) scripts that were tested on GNOME.

- ```audio-monitor``` is a bash script that monitors the bit depth and rate of the current audio track, whether it be via ALSA or PipeWire. It is useful for troubleshooting or monitoring a bit-perfect setup.

- ```py-pw-eq``` is a lightweight way to apply system-wide EQ to PipeWire. It has no GUI and is meant to be run as a daemon, providing a simpler alternative to other programs such as EasyEffects.

- ```pw-dac-rate``` is a python script that  detects the supported sample rates of ALL connected ALSA sound cards and updates PipeWire's ```clock.allowed-rates``` setting via ```pw-metadata``` to support them. As a result, bit-perfect can be achieved without having to write a config file.

- ```99-hires.conf``` is a sample config that allows PipeWire to automatically swap rates. It was made to match the capabilities of the Moondrop Dawn Pro. Place this in ```~/.config/pipewire/pipewire.conf.d/``` and restart PipeWire.

- ```old``` contains scripts that are unsupported but are kept for historical purposes.