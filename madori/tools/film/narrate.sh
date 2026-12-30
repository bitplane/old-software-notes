W=${WORK:?set WORK to the work folder}; R=~/oldcad-data
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
while IFS=$'\t' read -r id text; do
  [ -f $W/voice/$id.wav ] || timeout 300 $R/shared/voice/speak $W/voice/$id.wav "$(printf '%s' "$text" | sed 's/Madori/Mah-doh-ree/g; s/tsubo/tsoo-bo/g')" </dev/null >>$W/voice/log 2>&1 || echo FAIL $id
done < $W/scripts/script.tsv
