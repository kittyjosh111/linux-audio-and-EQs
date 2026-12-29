This dir contains scripts or configs relating to pipeiwre, gearing for a hifi setup.

For pw-rate-set, I know that we can use pipewire configs in ~/.config/pipewire/pipewire.conf.d/, but I wanted to try making a config-less setup. 

This script is meant to be running in the background and will force rates for the highest rate stream.

It will however cause a brief pause in all audio as the rate switch happens, which is pretty jarring.