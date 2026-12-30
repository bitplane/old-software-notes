# from the work folder: speak every line of script.txt into voice/ID.wav
grep -v '^#' script.txt | while IFS='|' read -r i t g; do ~/oldcad-data/shared/voice/speak voice/$i.wav "$t" </dev/null >voice/$i.log 2>&1 || echo FAIL $i; done
