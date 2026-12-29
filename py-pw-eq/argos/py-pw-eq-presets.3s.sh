#!/bin/bash
# Bash script that loads presets from a given folder to py-pw-eq.py.

eq_dir="$HOME/.config/argos/py-pw-eq"
mkdir -p $eq_dir

# The font sizes for the display in Argos' menu.
argos_font=11
header_font=13

# The text displayed in the top bar
top_bar_text="⫯⫰⫯"

######################################################################
## DO NOT MODIFY BELOW THIS LINE UNLESS YOU KNOW WHAT YOU ARE DOING ##
######################################################################

if ! systemctl --user is-active --quiet py-pw-eq.service; then
    top_bar_text="==="
elif [ ! -f "/tmp/py-pw-eq/apo.txt" ]; then
    top_bar_text="⫰⫰⫰"
fi

echo $top_bar_text
echo "---"
echo "APO EQ Presets:|iconName=system-run size=$header_font"
for filepath in "$eq_dir"/*; do
    filename=$(basename "$filepath")
    echo "- $filename | size=$argos_font bash='cp \"$filepath\" /tmp/py-pw-eq/apo.txt' terminal=false"
done
echo "---"
echo "- Disable EQ | size=$argos_font bash='rm /tmp/py-pw-eq/apo.txt' terminal=false"
