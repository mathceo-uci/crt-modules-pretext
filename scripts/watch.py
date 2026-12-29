#!/usr/bin/env python3
"""Show a web target in the browser, and rebuild it each time you save a source file.

    python3 scripts/watch.py hawaii-tg-web

Leave it running, and reload the page in the browser after each build. Stop it
with Ctrl+C. It uses only Python, so it works on macOS, Windows and Linux.

It starts the PreTeXt preview server and stops it at the end. If a server was
already running for this project, it uses that one and leaves it running.

It checks source/, external/css/, publication/ and xsl/ once a second. It also
makes the pictures again in two cases that PreTeXt does not notice: after a
change in tikzPreamble.tex, and after moving content (see build below).

It does not accept print targets, because rebuilding one loses any hand edits
to its .tex file.
"""
import os, re, signal, subprocess, sys, threading, time
from publish import ROOT, find_tool, picture_missing

FOLDERS = ("source", os.path.join("external", "css"), "publication", "xsl")
# Files that LaTeX or an editor writes, which are not sources.
IGNORED = (".aux", ".log", ".pdf", ".gz", ".tmp", ".swp", "~")


def snapshot():
    """{path: time of the last change} for every watched file."""
    times = {}
    for folder in FOLDERS:
        for where, _, names in os.walk(os.path.join(ROOT, folder)):
            for name in names:
                if name.startswith(".") or name.endswith(IGNORED):
                    continue
                path = os.path.join(where, name)
                try:
                    times[path] = os.path.getmtime(path)
                except OSError:  # deleted since os.walk listed it
                    pass
    return times


def run_pretext(*arguments):
    return subprocess.run(find_tool("pretext") + list(arguments), cwd=ROOT,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          text=True, encoding="utf-8", errors="replace")


def build(target, changed):
    """Build the target and show only the errors, or that it worked.

    PreTeXt names a generated picture by its place in the book, but makes it
    again only when its code changes. So after content is moved, the build
    fails or a page has a picture missing. `pretext generate` fixes that. It is
    fast, because it uses its copies of the pictures that did not change.
    """
    if any(os.path.basename(p) == "tikzPreamble.tex" for p in changed):
        run_pretext("generate", "-t", target)
    result = run_pretext("build", target)
    if (picture_missing(target) if result.returncode == 0
            else re.search(r"Cannot resolve URI.*generated-assets", result.stdout)):
        print("  Making the moved pictures...", flush=True)
        run_pretext("generate", "-t", target)
        result = run_pretext("build", target)
    if result.returncode == 0:
        print("  Built. Reload the page.", flush=True)
        return
    print("  The build failed:", flush=True)
    # Without the color codes, and each message once: PreTeXt repeats them at the end.
    lines = [re.sub(r"\x1b\[[0-9;]*m", "", line).strip() for line in result.stdout.splitlines()]
    for line in dict.fromkeys(lines):
        if line.startswith(("error:", "fatal:", "critical:")):
            print("   ", line, flush=True)


def start_server(target):
    """Start `pretext view`, which also opens the browser. If a server is
    already running, the command only opens the browser and ends."""
    server = subprocess.Popen(find_tool("pretext") + ["view", target], cwd=ROOT,
                              stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                              errors="replace")

    def show_address():
        # Reads everything, so that the server never waits for its output to be read.
        for line in server.stdout:
            address = re.search(r"https?://\S+" + re.escape(target) + r"\S*", line)
            if address:
                print("Pages:", address[0], flush=True)

    threading.Thread(target=show_address, daemon=True).start()
    return server


def main():
    if len(sys.argv) != 2 or not sys.argv[1].endswith("-web"):
        sys.exit("Usage: python3 scripts/watch.py <target>, where <target> is a web target, "
                 "such as hawaii-tg-web")
    target = sys.argv[1]
    if find_tool("pretext") is None:
        sys.exit("PreTeXt was not found. Install the version in README.md.")
    # A Windows terminal may not have every character that PreTeXt prints.
    sys.stdout.reconfigure(errors="replace")
    if not os.path.isdir(os.path.join(ROOT, "output", target)):
        print("First build...", flush=True)
        build(target, [])
    # Stop the server too when the script is ended from outside.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit())
    server = start_server(target)
    print(f"Watching the source files of {target}. Stop with Ctrl+C.", flush=True)
    before = snapshot()
    try:
        while True:
            time.sleep(1)
            now = snapshot()
            changed = sorted(p for p in before.keys() | now.keys() if before.get(p) != now.get(p))
            if changed:
                # Taken before the build, so a save during the build starts another one.
                before = now
                print(time.strftime("%H:%M:%S"), "changed:",
                      ", ".join(os.path.relpath(p, ROOT) for p in changed), flush=True)
                build(target, changed)
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        if server.poll() is None:
            server.terminate()


if __name__ == "__main__":
    main()
