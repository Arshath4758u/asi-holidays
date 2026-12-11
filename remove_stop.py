import pathlib
f = pathlib.Path("frontend/src/components/Footer.jsx")
t = f.read_text(encoding="utf8")
line = '          <p><Link to="/unsubscribe">Stop messages</Link></p>\n'
if t.count(line) == 1:
    f.write_text(t.replace(line, ""), encoding="utf8")
    print("Stop messages removed from footer")
else:
    print("Stop messages line not found, so it is already removed")
