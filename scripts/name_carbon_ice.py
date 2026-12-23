"""Compose Carbon Ice headings using the original SVG glyphs; no extra dependencies."""
import argparse, pathlib, re
from name_svg import GLYPHS, glyph_svg, header

PALETTE={"101011":"0d1117","291817":"131a22","663225":"394c5b","1b1514":"111820","4b3029":"27323e","58342b":"293745","b45b3a":"788c9a","bc572e":"7998b1","c49785":"899eaf","e4cfc5":"c9d4df","e99662":"aabfcf","e9b18f":"a8c0d0","f9e7d8":"edf4fa","ffbe90":"c2d6e5","fff2da":"f5fbff"}
STYLE="<style>text{font-family:system-ui,-apple-system,Segoe UI,sans-serif}.mono{font-family:ui-monospace,Consolas,monospace;letter-spacing:1.55px}.edge,.letter,.hot{fill:none;stroke-linecap:round;stroke-linejoin:bevel}.edge{stroke:#394c5b;stroke-width:9;opacity:.8}.letter{stroke:url(#metal);stroke-width:5.8}.hot{stroke:#f5fbff;stroke-width:1.8;stroke-dasharray:13 100;filter:url(#glow);animation:var(--shine,shine-a) var(--period,6.7s) linear var(--phase) infinite;opacity:.75}@keyframes shine-a{0%,12%{stroke-dashoffset:113;opacity:0}20%{opacity:.68}50%{stroke-dashoffset:0;opacity:.63}58%,100%{stroke-dashoffset:0;opacity:0}}@keyframes shine-b{0%,37%{stroke-dashoffset:113;opacity:0}45%{opacity:.63}66%{stroke-dashoffset:0;opacity:.58}73%,100%{stroke-dashoffset:0;opacity:0}}@keyframes shine-c{0%,5%{stroke-dashoffset:113;opacity:0}12%{opacity:.64}30%{stroke-dashoffset:0;opacity:.64}37%,100%{stroke-dashoffset:0;opacity:0}}@keyframes shine-d{0%,53%{stroke-dashoffset:113;opacity:0}60%{opacity:.72}84%{stroke-dashoffset:0;opacity:.55}90%,100%{stroke-dashoffset:0;opacity:0}}@media(prefers-reduced-motion:reduce){.hot{animation:none;opacity:0}}</style>"
PATTERN="<pattern id=\"carb\" width=\"8\" height=\"8\" patternUnits=\"userSpaceOnUse\"><path d=\"M-2 2L2 -2M0 8L8 0M6 10L10 6\" stroke=\"#718091\" stroke-width=\".45\" opacity=\".055\"/></pattern>"
PERIODS=(6.7,11.3,8.1,14.9,9.7,17.1,7.3,12.7,19.3,10.9,15.7)
PHASES=(-1.6,-7.3,-4.8,-11.2,-2.1,-15,-5.7,-8.9,-12.1,-1.2,-11.8)
TYPES=("a","c","b","d","a","b","c","d","a","b","c")

def carbon_ice(svg, offset=0, texture=True):
    svg=re.sub(r'#([0-9a-fA-F]{6})',lambda m:'#'+PALETTE.get(m[1].lower(),m[1]),svg)
    svg=svg.replace('stop-opacity=".22"','stop-opacity=".12"').replace('Animated geometric copper lettering','Animated geometric silver-blue lettering')
    svg=re.sub(r'<style>.*?</style>',lambda _: STYLE,svg,flags=re.S)
    i=offset
    def phase(_):
        nonlocal i
        j=i%11
        i+=1
        return f'style="--phase:{PHASES[j]}s;--period:{PERIODS[j]}s;--shine:shine-{TYPES[j]}"'
    svg=re.sub(r'style="--phase:[^"]*"',phase,svg)
    if texture:
        svg=svg.replace('</defs>',PATTERN+'</defs>',1)
        def add_texture(m):
            return m[1]+f'<rect x="1" y="1" width="{m[2]}" height="{m[3]}" rx="{m[4]}" fill="url(#carb)"/>'
        svg=re.sub(r'(<rect x="1" y="1" width="(\d+)" height="(\d+)" rx="(\d+)" fill="url\(#base\)" stroke="#[a-fA-F0-9]{6}"\s*/>)',add_texture,svg,count=1)
    return svg

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name",nargs="?",default="YOUR NAME")
    parser.add_argument("--width",type=int,choices=[480,960],default=960)
    parser.add_argument("--role",default="Your role")
    parser.add_argument("--focus",default="YOUR FOCUS / PORTFOLIO")
    parser.add_argument("--out",type=pathlib.Path,default=pathlib.Path("name-carbon-ice.svg"))
    parser.add_argument("--alphabet",type=pathlib.Path)
    args=parser.parse_args()
    if args.alphabet:
        args.alphabet.mkdir(parents=True,exist_ok=True)
        for c in GLYPHS:
            (args.alphabet/("dash.svg" if c=="-" else c+".svg")).write_text(carbon_ice(glyph_svg(c),ord(c)%11,False),encoding="utf-8")
    else:
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(carbon_ice(header(args.name,args.width,args.role,args.focus)),encoding="utf-8")

if __name__=="__main__":
    main()
