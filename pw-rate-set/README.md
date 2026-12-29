# pw-rate-set

For pw-rate-set, I know that we can use pipewire configs in ~/.config/pipewire/pipewire.conf.d/, but I wanted to try making a config-less setup. 

This script is meant to be running in the background and will force rates for the highest rate stream.

It will however cause a brief pause in all audio as the rate switch happens, which is pretty jarring.

Honestly I recommend just using the hires conf in the root folder of this repo, but this script will always force the highest rate, which might be somewhat useful.