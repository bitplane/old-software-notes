cd ~/work/dynacadd-atari; timeout ${TMO:-1500} python3 tools/take.py run/$AVI run/${AVI%.avi}.log "$@"
