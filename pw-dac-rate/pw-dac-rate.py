#!/usr/bin/env -S python3 -u
# Python3 script that reads supported rates of USB DACs, then forces PW to allow them.
# Meant to be installed to ~/.local/bin.

import os
import re
import time
import subprocess

def update_rates(default_rate = 48000, asound = '/proc/asound'):
    """Function that reads through all ALSA stream0s to get each DAC's 
    supported rates, then make a sorted set and write to pw-metadata."""

    rates = []
    for each in os.listdir(asound):
        if "card" in each:
            alsa_stream = os.path.join(asound, each, 'stream0')
            try:
                if os.path.isfile(alsa_stream):
                    with open(alsa_stream, "r") as file:
                        for line in file:
                            if "Rates:" in line:
                                matches = re.findall(r"\d+", line)
                                for rate in matches:
                                    rates.append(int(rate))
            except:
                continue
    if rates:
        rates = sorted(set(rates)) #dedup and sort
        str_rates = "[ "
        for each in rates:
            str_rates += f"{each} "
        str_rates += "]"
    else:
        str_rates = f"[ {default_rate} ]"
    print(f"Adding support for the following rates: {str_rates}")
    return subprocess.run(
        ["pw-metadata", "-n", "settings", "0", "clock.allowed-rates", str_rates],
        stdout=subprocess.DEVNULL,
        check=True
    )

def watch_udev_sound(debounce = 1.0):
    """Function that watches udev for sound cards. On a change,
    trigger UPDATE_RATES."""

    saved_time = 0.0
    udev_mon = subprocess.Popen(
        ["udevadm", "monitor", "--udev", "--subsystem-match=sound"],
        stdout=subprocess.PIPE,
        text=True,
    )
    for line in udev_mon.stdout:
        this_time = time.time()
        if this_time > saved_time + debounce:
            if "add" in line or "remove" in line or "change" in line:
                saved_time = this_time
                print(f"  - udevadm reports sound card changes at {this_time}.")
                update_rates()

update_rates() #first run
watch_udev_sound() #then watch
