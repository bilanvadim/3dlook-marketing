# Render <name>.html to <name>.png with headless Chrome (same flags as the kit's build.py).
import re, sys, subprocess, os
from PIL import Image
for name in sys.argv[1:]:
    html = open(name + '.html').read()
    m = re.search(r'<meta name="size" content="(\d+)x(\d+)"', html); W, H = m.groups() if m else ('1774', '1158')
    png = os.path.abspath(name + '.png')
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                    '--window-size=%s,%s' % (W, H), '--virtual-time-budget=4000', '--allow-file-access-from-files',
                    '--screenshot=' + png, 'file://' + os.path.abspath(name + '.html')], capture_output=True)
    print(name, Image.open(png).size)
