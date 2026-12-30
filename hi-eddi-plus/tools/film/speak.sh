# speak.sh : makes the voice lines that are missing in WORK/voice (these tools sit in WORK/scripts)
cd "$(dirname "$0")/.."; S=~/oldcad-data/shared/voice/speak; while IFS="|" read -r id t; do id=${id// /}; [ -s voice/$id.wav ] || $S $PWD/voice/$id.wav "${t# }"; done < script.txt
