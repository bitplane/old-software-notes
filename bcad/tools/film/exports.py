"""Save and reopen the bracket through bCAD's own file menus."""
import sys
import bc
from actions import EXIT, points

ZOOM = ["T:v,1"] + points("15 -16", "383 231") + EXIT
NAME = ["k:End", "k:Return", "w:.5"]

def open_native():
    bc.do("66,57", "w:.6", *NAME, r"l:c:\bcad\bracket.bdf",
          "w:.8", "L", "w:.75", "463,133", "w:.6")
    bc.shot("opened-bdf")

def save_exports():
    bc.do(r"D:c:\film\bracket")
    bc.do("T:h,1", "P:3,1,2", *points("16 17", "392 225"), *EXIT)
    bc.do("T:d,3", "l:0 0", "w:.6", *NAME, r"l:c:\film\bracket", "w:.8", *EXIT)
    bc.do("T:h,2", *EXIT, *ZOOM, r"X:c:\film\screen")
    bc.shot("reopened-detail")

def open_dxf():
    bc.do("N", "T:d,6", *NAME, r"l:c:\film\bracket.dxf", "w:1.6")
    bc.shot("dxf-result")

def open_macro():
    bc.do("N", "T:d,4", *NAME, r"l:c:\film\bracket.mcr", "w:.8",
          "l:0 0", "w:.8", *EXIT, *ZOOM)
    bc.shot("opened-mcr")

if __name__ == "__main__":
    for operation in sys.argv[1:]:
        {"native": open_native, "export": save_exports,
         "dxf": open_dxf, "macro": open_macro}[operation]()
