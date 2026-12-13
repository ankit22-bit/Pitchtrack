import pathlib
w=pathlib.Path(__file__).parent/'web'
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">
<meta name="theme-color" content="#08100c"><title>PitchTrack</title>
<style>{(w/'style.css').read_text()}</style></head><body>
{(w/'body.html').read_text()}
<script>{(w/'core.js').read_text()}</script>
<script>{(w/'ui.js').read_text()}</script>
</body></html>'''
out=pathlib.Path(__file__).parent/'dist'; out.mkdir(exist_ok=True)
(out/'index.html').write_text(html); print(len(html),'bytes')
