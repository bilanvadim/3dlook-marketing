"""Generate one image with Seedream 5.5 via oo fusion-api and download it.
Usage: gen.py <outdir> <name> <size WxH> <prompt_file> [ref_url_or_file ...]
Writes <outdir>/<name>.png and <outdir>/<name>.json (contains the temporary result URL, usable as a reference)."""
import json, subprocess, sys, os
outdir, name, size, pfile = sys.argv[1:5]
refs = sys.argv[5:]
prompt = open(pfile, encoding='utf-8').read().strip()
payload = {"model": "doubao-seedream-5-5-261028", "prompt": prompt, "size": size,
           "response_format": "url", "output_format": "png", "watermark": False}
if os.environ.get("BG"): payload["background"]=os.environ["BG"]
ref_urls = []
for r in refs:
    if r.startswith('http'):
        ref_urls.append(r)
    elif r.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):  # local image -> data URI (flattened on white)
        import base64, io
        from PIL import Image
        im = Image.open(r).convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
        buf = io.BytesIO(); bg.convert('RGB').save(buf, 'JPEG', quality=92)
        ref_urls.append('data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode())
    else:  # a previous <name>.json result
        ref_urls.append(json.load(open(r))['data']['data'][0]['url'])
if ref_urls:
    payload["image"] = ref_urls[0] if len(ref_urls) == 1 else ref_urls
pj = os.path.join(outdir, name + '.req.json')
json.dump(payload, open(pj, 'w'))
r = subprocess.run(['oo', 'connector', 'run', 'fusion-api', '--action', 'doubao_text_to_image_seedream_generate', '--data', '@' + pj, '--json'],
                   capture_output=True, text=True)
try:
    d = json.loads(r.stdout)
    url = d['data']['data'][0]['url']
except Exception:
    sys.exit(f'{name}: FAIL {r.stdout[-600:]} {r.stderr[-300:]}')
json.dump(d, open(os.path.join(outdir, name + '.json'), 'w'))
r2 = subprocess.run(['oo', 'file', 'download', url, outdir, '--name', name, '--ext', 'png'], capture_output=True, text=True)
print(name, 'ok' if r2.returncode == 0 else 'download FAIL ' + r2.stdout[-200:] + r2.stderr[-200:])
