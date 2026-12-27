"""Check local README visual links and parse the checked-in SVGs."""
from pathlib import Path
import re, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
readme=(root/'README.md').read_text(encoding='utf-8')
assets=[]
for target in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',readme):
    if target.startswith(('https://','http://')): continue
    asset=(root/target).resolve()
    assert root in asset.parents and asset.is_file(),f'Missing local README asset: {target}'
    assets.append(asset)
for asset in assets:
    if asset.suffix=='.svg':
        svg=ET.parse(asset).getroot()
        assert svg.tag=='{http://www.w3.org/2000/svg}svg',f'Invalid SVG root: {asset.name}'
        assert not any(e.tag.rsplit('}',1)[-1]=='script' for e in svg.iter()),f'SVG must not contain script: {asset.name}'
assert assets, 'Expected profile visual assets'
print(f'Validated {len(assets)} local README visuals')
