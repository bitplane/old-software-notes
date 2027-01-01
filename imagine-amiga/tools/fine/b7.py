exec(open(__file__.replace("b7","drv")).read())
clear(); load("plane-color.iob", pick=False); load("two-grouped.iob", pick=False); pickall(); d("amiga:g"); wait(3); save("group-in-group.iob"); shot("m-group-in-group")
clear(); load("plane.iob"); mode("4"); d("amiga:a"); wait(2); shot("edges"); sub(152, 153); shot("m-plane-sharp"); mode("1"); save("plane-sharp-edges.iob")
clear(); load("plane.iob"); mode("5"); d("amiga:a"); wait(2); sub(152, 195); shot("subg")
