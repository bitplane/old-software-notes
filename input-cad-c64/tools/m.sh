# m.sh : macros for test drawings. Source drive with a list of actions.
cd $HOME/work/input-cad-c64
save(){ echo "w:1 k:Escape w:2 k:Escape w:2 k:s w:3 k:n w:2 t:testpic$1 w:1 k:Return w:2 k:s w:9 k:Escape w:3"; }
draw(){ echo "k:z w:3 k:Return w:3"; }
