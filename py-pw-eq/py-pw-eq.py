#!/usr/bin/env -S python3 -u
# Python3 script that reads APO files from apo.txt, then creates a virtual node with EQ adjustments.
# The node then outputs audio to the default PipeWire sink.
# Meant to be installed to ~/.local/bin.

import subprocess
import time
import os

def read_apo(txt_file, debug = False):
    """Function that reads APO files and parses lines. Returns PW_BANDS."""

    pw_bands = []
    translation_layer = {
        "pk": "bq_peaking",
        "lsc": "bq_lowshelf",
        "hsc": "bq_highshelf",
    }
    with open(txt_file, mode="r") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            identifier, values = line.split(":")
            identifier = identifier.lower()
            values = values.lower().strip().split()
            if "preamp" in identifier:
                pw_bands.append( #apparently this works lol
                  f"{{ type = bq_highshelf, freq = 0, gain = {values[0]}, q = 1.0 }}"
                )
            elif "filter" in identifier and "on" in values: #only parse on bands
                band_type = values[values.index("on") + 1]
                freq = values[values.index("fc") + 1]
                gain = values[values.index("gain") + 1]
                quality = values[values.index("q") + 1]
                pw_bands.append(
                  f"{{ type = {translation_layer[band_type]}, freq = {freq}, gain = {gain}, q = {quality} }}"
                )
        pw_bands = "\n".join(pw_bands)
        pw_bands = f"[{pw_bands}]"
        if debug:
            print(pw_bands)
        return pw_bands

def load_eq(pw_bands, apo_conf_path):
    """Function to load the EQ Node using bands from PW_BANDS"""

    #template config that will be passed to pipewire. filter.smart makes other apps run through it.
    eq_config_template = f"""
    context.spa-libs = {{
        audio.convert.* = audioconvert/libspa-audioconvert
        support.*       = support/libspa-support
    }}
    context.modules = [
        {{ name = libpipewire-module-protocol-native }}
        {{ name = libpipewire-module-client-node }}
        {{ name = libpipewire-module-adapter }}
        {{
            name = libpipewire-module-filter-chain
            args = {{
                node.description = "Python PipeWire EQ Node"
                media.name = "py-pw-eq node"
                filter.graph = {{
                    nodes = [
                        {{
                            type = builtin
                            name = eq
                            label = param_eq
                            config = {{
                                filters = {pw_bands}
                            }}
                        }}
                    ]
                    links = []
                }}
                audio.channels = 2
                audio.position = [ FL FR ]
                capture.props = {{
                    node.name = "py-pw-eq_input.eq"
                    media.class = Audio/Sink
                    filter.smart = true
                }}
                playback.props = {{
                    node.name = "py-pw-eq_output.eq"
                    node.passive = true
                }}
            }}
        }}
    ]
    """
    conf_path = os.path.join(apo_conf_path, "py-pw-eq.conf")
    with open(conf_path, "w") as pypweq_conf:
        pypweq_conf.write(eq_config_template)
    return subprocess.Popen(["pipewire", "-c", conf_path])

def check_master(apo_conf_path):
    """Function that sets up the folder for our configs,
    as well as toggling EQ and getting last edit time."""

    os.makedirs(apo_conf_path, exist_ok=True)
    master_APO = os.path.join(apo_conf_path, "apo.txt")
    if not os.path.isfile(master_APO):
        eq_on = False
        last_modified = 0.0
    else:
        eq_on = True
        last_modified = os.path.getmtime(master_APO)
    return eq_on, last_modified

def stop_eq(pw_subprocess):
    if pw_subprocess:
        print(f"  - Killing old node with ID {pw_subprocess.pid}...")
        pw_subprocess.terminate()
        pw_subprocess.wait()

def main(apo_conf_path = "/tmp/py-pw-eq/", debug = False):
    """Bring it all together."""

    saved_modified = time.time()
    pw_subprocess = None
    try:
        os.remove(os.path.join(apo_conf_path, "py-pw-eq.conf"))
    except:
        pass
    try:
        print(f"Python PipeWire EQ started. Current timestamp is {saved_modified}.")
        while True:
            eq_on, last_modified = check_master(apo_conf_path)
            if eq_on and last_modified != saved_modified:
                stop_eq(pw_subprocess)
                saved_modified = last_modified
                pw_bands = read_apo(os.path.join(apo_conf_path, "apo.txt"), debug)
                pw_subprocess = load_eq(pw_bands, apo_conf_path)
                print(f"  - New EQ applied with ID {pw_subprocess.pid}...")
            elif not eq_on and pw_subprocess:
                stop_eq(pw_subprocess)
                pw_subprocess = None
                saved_modified = 0.0
                print(f"  - Stopping EQ...")
            time.sleep(2)
    except KeyboardInterrupt:
        pass
    finally:
        stop_eq(pw_subprocess)

if __name__ == "__main__":
    # usage: move APOs to /tmp/py-pw-eq/apo.txt. To disable, remove that file.
    main() #you can pass in a different place to store the apo.txt and .conf files