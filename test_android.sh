#!/bin/bash
# speelt de testversie kort op een virtuele telefoon en bewaart schermfoto's
A=com.taponegames.snowdash
shot(){ adb exec-out screencap -p > "shots/$1.png"; echo "$1: $(adb shell dumpsys activity activities | grep -m1 -E 'topResumedActivity|ResumedActivity')"; }
adb install -r app-debug.apk || exit 1
adb shell settings put secure immersive_mode_confirmations confirmed
adb shell settings put global hide_error_dialogs 1
adb logcat -c
sleep 40
adb shell am start -W -n $A/.MainActivity
sleep 1; shot 0-start
sleep 25; shot 1-menu
S=$(adb shell wm size | grep -oE '[0-9]+x[0-9]+' | tail -1); W=${S%x*}; H=${S#*x}
adb shell input tap $((W/2)) $((H*92/100)); sleep 3; shot 2-play
for i in 1 2 3 4; do adb shell input tap $((W/3)) $((H/2)); sleep 0.6; done; shot 3-play
adb shell input keyevent BACK; sleep 2; shot 4-back-is-pause
adb shell input keyevent BACK; sleep 90; shot 5-game-over
adb shell input tap $((W*74/100)) $((H*755/1000)); sleep 8; shot 5b-share
adb shell input keyevent BACK; sleep 3
adb shell input keyevent BACK; sleep 2; shot 6-back-is-menu
adb shell input keyevent BACK; sleep 2; shot 7-after-back
adb shell input keyevent BACK; sleep 8; shot 8-home
adb shell dumpsys activity activities | grep -m1 -E "topResumedActivity" | grep -q $A && { echo "BACK DID NOT LEAVE"; LEFT=no; }
adb shell am start -W -n $A/.MainActivity; sleep 6; shot 9-again
adb logcat -d | grep -iE "capacitor|chromium.*console|AndroidRuntime" > shots/log.txt
tail -80 shots/log.txt
# klein overzichtsplaatje in het logboek
sudo apt-get install -y -q imagemagick >/dev/null 2>&1
montage shots/*.png -resize 300x -tile 5x -geometry +4+4 -quality 60 shots/all.jpg && { echo IMG_BEGIN; base64 -w 1000 shots/all.jpg; echo IMG_END; }
if grep -q "js.error" shots/log.txt; then echo "GAME ERROR"; exit 1; fi
if grep -q "FATAL EXCEPTION" shots/log.txt; then echo "APP CRASHED"; exit 1; fi
adb shell pidof $A || { echo "APP NOT RUNNING"; exit 1; }
[ -z "$LEFT" ] || exit 1
