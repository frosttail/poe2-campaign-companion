import json
from pathlib import Path
root=Path(__file__).parent
obj=json.loads((root/'data/campaign.json').read_text(encoding='utf8'))
html=(root/'src/index.html').read_text(encoding='utf8').replace('__DATA__',json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
(root/'dist/index.html').write_text(html,encoding='utf8')
print('Built dist/index.html')
