# Open every drawing again (names in tools/todo), save the program's own picture (.pic) and save it back for comparison.
src = open(os.path.join(os.path.dirname(W), "tools", "draw.py")).read()
exec(src[src.index("def warm"):src.index("for name in open(")])
restart()
for name in open(os.path.join(os.path.dirname(W), "tools", "todo")).read().split():
    clear_all(); load(name, 4); ok = savescreen("pic/" + name) and save("back/" + name)
    print(name, "ok" if ok else "FAIL", flush=True)
    if not ok: restart()
