#!/usr/bin/env bash
# Run on a private copy of the reopened film drawing. Each mode leaves the
# drawing in memory so the native master stays in its saved presentation state.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
source "$here/draw.sh"

transfer() {
    menu 333 420 221
    ui "click:$1,$2"
    sleep .64
    num "$3"
    sleep .85
}

output() {
    ui go:302,200 click:256,174 go:315,709
    cmd "OUTPUT $1"
    sleep .6
}

postscript() {
    output POSTSCRPT
    ui click:346,494 click:543,493 click:741,494 "click:737,$1" click:930,648
    sleep .55
    num Cradle
    sleep .7
}

printer() {
    output PRINTER
    ui click:785,628
    num "$1"
    sleep .45
    ui click:485,470 click:557,664 click:968,675
    sleep .55
    num "$2"
    sleep 1
}

plotter() {
    output PLOTTER
    ui click:676,578
    num "$1"
    sleep .55
    ui click:379,492 click:669,494 click:210,648 click:679,650 click:1034,660
    sleep .55
    num "$2"
    sleep .8
}

case ${1:-} in
    unclip) menu 530 623 317 ;;
    ps) postscript 578 ;;
    eps) postscript 613 ;;
    iff) printer ILBM072.PNT Cradle ;;
    img) printer IMG072.PNT Cradle ;;
    pcl) printer LASRJETD.PNT CradlePCL ;;
    epson) printer LQ-1000.PNT CradleEpson ;;
    hpgl) plotter HP-7580.PLT CradleHPGL ;;
    dmpl) plotter DMPL42.PLT CradleDMPL ;;
    calcomp) plotter 907_1023.PLT CradleCalcomp ;;
    gem) plotter GEM.PLT Cradle ;;
    fig)
        left_view
        cmd 'CREATE DEFFIG'
        ui click:203,556 go:537,728
        end
        pos 0,0
        end
        sleep .55
        num Cradle ;;
    dxf2) transfer 559 523 Cradle2 ;;
    def)
        layer LAYERON 0
        layer LAYERON 1
        transfer 399 523 Cradle ;;
    model)
        layer SELLAYER 0
        layer LAYERON 1
        ui click:254,210 go:318,708 ;;
    dxf3) transfer 720 523 Cradle3 ;;
    imagine) transfer 399 558 CradleImagine ;;
    sculpt) transfer 560 558 CradleSculpt ;;
    lightwave) transfer 720 558 CradleLightWave ;;
    videoscape) transfer 882 558 CradleVideo ;;
    caligari) transfer 400 594 CradleCaligari ;;
    *) echo "Specify one output or model" >&2; exit 2 ;;
esac
