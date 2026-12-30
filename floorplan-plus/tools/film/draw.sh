#!/usr/bin/env bash
# Drive a blank 640x480 FloorPlan Plus 2.0 window. Run via take.sh in tools/box.
source "$(dirname "${BASH_SOURCE[0]}")/drive.sh"

# Times are seconds from the beginning of this scene. During rehearsal,
# keep the normal mouse and dialog timing but skip the longer narrated holds.
cue() {
    [[ ${FP_REHEARSE:-0} = 0 ]] || return 0
    local delay
    delay=$(awk -v origin="$scene_time" -v now="$EPOCHREALTIME" -v offset="$1" \
        'BEGIN {printf "%.3f", (origin + offset > now ? origin + offset - now : 0)}')
    sleep "$delay"
}

label() {
    click "$1" "$2"
    click "$(($1+36))" "$2"
    type_text "$3"
    key Return
}

text_size() {
    click 14 326
    click 602 85
    # The current size is already selected when this dialog opens.
    type_text "$1"
    click 352 318
}

scene_intro() {
    cue 4.4
    point 161 85
    cue 9.2
    point 320 250
}

scene_setup() {
    cue 4.5
    click 628 470
    cue 5.2
    point 370 470
    cue 7.5
    point 533 470
    cue 10.1
    click 164 26
    cue 11.8
    click 208 182
    click 607 470
}

scene_top() {
    cue .9
    click 14 138
    cue 4.4
    click 176 156
    cue 6.4
    point 464 156
    cue 11.3
    btn
}

scene_return() {
    cue .9
    click 464 156
    point 464 348
    cue 4.2
    btn
    cue 5.1
    click 464 348
    click 176 348
    cue 7.8
    click 176 348
    click 176 156
    cue 11.8
    click 14 110
    click 628 470
    click 574 470
    click 607 470
    click 164 26
    click 214 268
    point 524 397
}

scene_door() {
    cue 1.4
    click 160 55
    cue 3.8
    click 328 344
    cue 7.0
    point 328 344
    btn
}

scene_door_options() {
    cue 2.9
    click 602 85
    cue 5.0
    click 434 220
    key Home shift+End
    type_text "4'"
    cue 8.9
    click 207 313
    cue 12.8
    click 338 305
    point 482 404
}

scene_window() {
    cue 3.1
    click 191 55
    cue 6.3
    click 320 146
    cue 9.2
    point 320 146
    btn
    click 14 110
}

scene_bench() {
    cue 3.0
    click 14 244
    cue 5.2
    click 248 168
    point 392 204
    cue 8.4
    btn
}

scene_storage() {
    cue 1.4
    click 188 252
    click 296 300
    cue 4.6
    click 344 252
    click 452 300
    cue 7.3
    point 332 276
}

scene_bench_label() {
    cue .75
    text_size "1'"
    cue 5.2
    click 286 190
    cue 7.4
    click 328 190
    cue 10.0
    type_text 'PACKING BENCH'
    key Return
}

scene_rack_labels() {
    cue 1.25
    label 220 285 'SACKS'
    cue 5.75
    label 390 285 'SACKS'
    point 516 309
}

scene_route() {
    cue 2.6
    click 14 218
    click 320 336
    click 320 312
    cue 5.4
    click 308 324
    click 320 312
    cue 7.4
    click 332 324
    click 320 312
    click 14 110
}

scene_measure_area() {
    cue 3.4
    click 462 55
    click 176 156
    cue 5.2
    click 464 156
    click 464 348
    click 176 348
    cue 8.3
    click 176 348 3
    cue 14.4
    key Return
    key Escape
}

scene_dim_room() {
    cue 1.3
    click 431 55
    click 188 132
    cue 5.0
    click 476 132
    cue 9.4
    click 304 222
    cue 12.5
    click 500 156
    click 500 348
    cue 15.2
    click 304 222
    click 14 110
}

scene_dim_width() {
    cue 1.3
    click 431 55
    cue 3.3
    click 300 276
    cue 5.3
    click 348 276
    cue 9.0
    click 304 222
    click 14 110
    point 502 55
}

scene_finish() {
    cue .9
    text_size "2'"
    label 202 418 'SEED PACKING ROOM'
    click 14 110
    point 502 55
}

scene_save() {
    cue 3.6
    key alt+f a
    cue 5.05
    type_text "${FP_NAME:-SEEDROOM}.FP2"
    key Return
    cue 9.1
    key alt+f o
    cue 10.65
    type_text "${FP_NAME:-SEEDROOM}.FP2"
    key Return
    cue 14.2
    click 14 110
    point 502 55
}

scene_print() {
    cue 2.1
    key alt+f p
    cue 5.65
    point 216 160
    cue 6.85
    point 358 160
    cue 8.85
    point 367 229
    cue 11.4
    key Escape
    point 502 55
}
