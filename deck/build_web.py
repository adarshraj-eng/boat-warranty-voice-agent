"""Builds docs/deck/index.html from deck.html, with audio players on the demo slide."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / "deck/deck.html").read_text(encoding="utf-8")
CSS = """
@media screen{body{background:#d9dde4;width:1280px;margin:0 auto}.s{margin:0 0 24px}}
audio{display:block;width:100%;height:44px;margin:6px 0 12px}
.bar{padding:14px 72px;font-size:18px}.bar a{color:#14171f}
@media print{.bar{display:none}}
</style>"""
JS = """<script>
const fit=()=>{document.body.style.zoom=Math.min(1.5,document.documentElement.clientWidth/1280)};
addEventListener("resize",fit);fit();
const go=()=>{if(location.hash==="#demo")document.getElementById("demo").scrollIntoView()};
addEventListener("load",go);document.fonts.ready.then(go);
document.querySelectorAll("audio").forEach((a,_,all)=>a.addEventListener("play",()=>all.forEach(b=>b!==a&&b.pause())));
</script></body>"""
PDF = "https://github.com/adarshraj-eng/boat-warranty-voice-agent/blob/main/deck/Asha_boAt_Pitch_Deck.pdf"
def once(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
once("</style>", CSS)
once('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="viewport" content="width=1280">')
once("<body>", f'<body>\n<p class="bar"><a href="{PDF}">PDF version of this deck</a></p>')
once("</body>", JS)
s = re.sub(r'<!--BTN-->.*?<!--/BTN--><br>', '', s)
s, n = re.subn(r'<a [^>]*href="[^"]*/audio/(\w+)\.mp3">([^<]+)</a>(?:<br>)?',
               r'<span style="display:block;font-size:20px">\2</span><audio controls preload="metadata" aria-label="\2" src="../audio/\1.mp3"></audio>', s)
assert n == 2, n
once("<b>Or play a recorded call</b><br>", "<b>Or play a recorded call</b>")
out = root / "docs/deck/index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(s, encoding="utf-8", newline="\n")
