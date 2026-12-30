cd $HOME/work/cadpak-64
c1541 draw.d64 -list 2>/dev/null | grep -v -i -E 'cbm|image'
cd ex; for n in $(c1541 ../draw.d64 -list 2>/dev/null | grep -E ' prg' | grep -v '\*prg' | sed -E 's/^[0-9]+ +"([^"]+)".*/\1/'); do c1541 ../draw.d64 -read "$n" "$n" >/dev/null 2>&1; done; ls -l
