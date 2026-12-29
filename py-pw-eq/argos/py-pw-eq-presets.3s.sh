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
echo "APO EQ Presets:|iconName=view-more-horizontal-symbolic size=$header_font"
for filepath in "$eq_dir"/*; do
    filename=$(basename "$filepath")
    echo "- $filename | size=$argos_font bash='cp \"$filepath\" /tmp/py-pw-eq/apo.txt' terminal=false"
done
echo "---"
echo "Disable EQ |iconName=audio-volume-muted-symbolic size=$header_font bash='rm /tmp/py-pw-eq/apo.txt' terminal=false"
echo "---"
echo "Restart py-pw-eq.service |iconName=view-refresh-symbolic size=$header_font bash='systemctl --user restart py-pw-eq.service' terminal=false"
echo "Stop py-pw-eq.service |iconName=process-stop-symbolic size=$header_font bash='systemctl --user stop py-pw-eq.service' terminal=false"
