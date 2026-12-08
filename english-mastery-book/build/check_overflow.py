"""Find elements wider than the printable A4 text width (174 mm) in build/out/book.html.

Usage: build/.venv/Scripts/python build/check_overflow.py   (run after build.py)
"""
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BUILD = Path(__file__).resolve().parent
out = BUILD / "out"
html = (out / "book.html").read_text(encoding="utf-8")
probe = r"""<script>
(function(){const r=[];const W=document.body.clientWidth;
document.querySelectorAll('table,pre,h1,h2,h3,p,li,blockquote,td').forEach(e=>{const b=e.getBoundingClientRect();
if(b.right>W+1||e.scrollWidth>e.clientWidth+2){let s=e;while(s&&!s.id)s=s.parentElement;
r.push(e.tagName+' near #'+(s?s.id:'?')+' w='+Math.round(e.scrollWidth)+' : '+e.textContent.slice(0,70).replace(/\s+/g,' '))}});
const d=document.createElement('pre');d.id='OVERFLOW';d.textContent='COUNT='+r.length+'\n'+r.slice(0,80).join('\n');document.body.appendChild(d);})();
</script>"""
(out / "probe.html").write_text(html.replace("</body>", probe + "</body>")
                                .replace("<body>", '<body style="width:658px">'), encoding="utf-8")
chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
res = subprocess.run([chrome, "--headless=new", "--disable-gpu",
                      f"--user-data-dir={(BUILD / '.chrome-profile').resolve()}",
                      "--window-size=700,1000", "--dump-dom", (out / "probe.html").resolve().as_uri()],
                     capture_output=True, timeout=900)
dom = res.stdout.decode("utf-8", "replace")
m = re.search(r'<pre id="OVERFLOW">(.*?)</pre>', dom, re.S)
print(m.group(1) if m else f"probe not found (DOM length {len(dom)})")
