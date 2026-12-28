// Runs Python away from the page, so that an endless loop cannot freeze it.
const V = "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/";
let ready = null;
function boot() {
  if (!ready) ready = (async () => { importScripts(V + "pyodide.js"); return loadPyodide({ indexURL: V }); })();
  return ready;
}
const RUN = `
import io, contextlib, traceback, json
def _go(setup, src, chk):
    ns = {"__name__": "__main__", "_src": src}
    res = []
    ns["check"] = lambda c, m: res.append([bool(c), m])
    buf = io.StringIO()
    err = ""
    with contextlib.redirect_stdout(buf):
        try:
            if setup: exec(setup, ns)
            exec(compile(src, "your code", "exec"), ns)
        except BaseException as e:
            t = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == "your code"]
            line = getattr(e, "lineno", None) if isinstance(e, SyntaxError) else (t[-1].lineno if t else None)
            err = (f"Line {line}\\n" if line else "") + f"{type(e).__name__}: {e}"
        out = buf.getvalue()
        if chk and not err:
            try: exec(chk, ns)
            except BaseException as e: res.append([False, f"A test stopped with {type(e).__name__}: {e}"])
    return json.dumps({"out": out[:20000], "err": err, "res": res})
_go
`;
onmessage = async e => {
  const { id, setup, src, chk } = e.data;
  try {
    const py = await boot();
    postMessage({ id, ready: true });
    if (id === 0) return;
    await py.loadPackagesFromImports((setup || "") + "\n" + src + "\n" + (chk || ""));
    const go = py.runPython(RUN);
    postMessage({ id, r: JSON.parse(go(setup || "", src, chk || "")) });
  } catch (x) { postMessage({ id, fail: String(x && x.message || x) }); }
};
