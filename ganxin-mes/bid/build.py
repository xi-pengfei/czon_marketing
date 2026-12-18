from pathlib import Path
from base64 import b64encode
root=Path(__file__).parent
s=(root/'template.html').read_text()
s=s.replace('<link rel="stylesheet" href="work.css">',"<style>"+(root/"work.css").read_text()+"</style>").replace('<script src="work.js"></script>',"<script>"+(root/"work.js").read_text()+"</script>")
s=s.replace('<script src="topics.js"></script>',"<script>"+(root/"topics.js").read_text()+"</script>")
for f in ('core.js','deck.js'):
 s=s.replace('<script src="'+f+'"></script>',"<script>"+(root/f).read_text()+"</script>")
s=s.replace('<link rel="stylesheet" href="deck.css">',"<style>"+(root/"deck.css").read_text()+"</style>")
s=s.replace('<script src="motion.js"></script>',"<script>"+(root/"motion.js").read_text()+"</script>")
s=s.replace('<link rel="stylesheet" href="motion.css">',"<style>"+(root/"motion.css").read_text()+"</style>")
for f in ('mark.svg','mark-light.svg','board.png'):
 s=s.replace(f,'data:image/'+('png' if f.endswith('png') else 'svg+xml')+';base64,'+b64encode((root/f).read_bytes()).decode())
(root/'index.html').write_text(s)
