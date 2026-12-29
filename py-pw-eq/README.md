# py-pw-eq

While comprehensive options for audio EQ exist for PipeWire ([EasyEffects](https://github.com/wwmm/easyeffects) / [Mini-EQ](https://github.com/bhack/mini-eq)), I believe that they offer features beyond what I really want, which is simply to apply APO presets system-wide.

This directory contains a script meant to be run as a daemon that applies EQ via configs to ```libpipewire-module-filter-chain``` on a virtual PipeWire node. Since the ```filter.smart``` arg routes audio from applications through the node, this effectively allows for system-wide EQ.

The script will create a folder to store its configs and read APO files from. The default location is `/tmp/py-pw-eq/`. EQ settings are read from ```apo.txt``` inside that folder, and PipeWire configs are generated in `py-pw-eq.conf` in the same folder.

To disable EQ, delete the ```apo.txt``` file. To load an APO file, overwrite the contents of ```apo.txt``` with your desired configuration. The script polls for changes to ```apo.txt``` every 2 seconds, allowing for hot-swappable EQ functionality.

An Argos script is located in ```argos/```, which provides an example implementation of how to control the applied EQ.

## installation

1. Copy ```py-pw-eq.py``` to ```~/.local/bin```. Give it executable perms via ```chmod +x py-pw-eq.py```.
2. Optionally, copy ```py-pw-eq.service``` to ```~/.config/systemd/user/```. Enable and start it with ```systemctl --user enable --now py-pw-eq.service```.
3. Optionally, copy ```py-pw-eq-presets.3s.sh``` to ```~/.config/argos/``` if you use Argos. Give it executable perms. Then, place your EQs in the directory ```~/.config/argos/py-pw-eq/```.

## usage

- To load in an EQ APO text file, overwrite the contents of ```/tmp/py-pw-eq/apo.txt```. An example command is ```cp koss.txt /tmp/py-pw-eq/apo.txt```.

- To disable EQ, remove ```/tmp/py-pw-eq/apo.txt```. An example command is ```rm /tmp/py-pw-eq/apo.txt```.

## notes

**Currently, this script only supports peaking, low-shelf, high-shelf, low-pass, and high-pass filters**. It is meant to be simple and similar in featureset to DAC dongles like the Crinear Protocol Micro / Moondrop FreeDSP Mini.

If you don't want to use /tmp/ to store the config or APO, you can modify ```py-pw-eq.py``` and put in your own folder to ```main()```. You can also turn on debug mode to see what bands are written into the pipewire config. An example of this is as follows: ```main("/home/XXX/.config/py-pw-eq/", debug=True)```.
