"""Generate a public-repository project dashboard without any external service."""
import argparse, json, os, pathlib, random, re, urllib.parse, urllib.request, xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parents[1]
NS="http://www.w3.org/2000/svg"
ET.register_namespace("",NS)
def api(path):
    req=urllib.request.Request("https://api.github.com"+path,headers={"Accept":"application/vnd.github+json","User-Agent":"public-project-dashboard","X-GitHub-Api-Version":"2022-11-28"})
    token=os.environ.get("GITHUB_TOKEN")
    if token: req.add_header("Authorization","Bearer "+token)
    with urllib.request.urlopen(req,timeout=25) as resp:
        return json.load(resp),resp.headers
def commits(repo):
    rows,headers=api("/repos/"+repo["full_name"]+"/commits?"+urllib.parse.urlencode({"sha":repo["default_branch"],"per_page":1}))
    link=headers.get("Link","")
    last=re.search(r'<[^>]*[?&]page=(\d+)[^>]*>;\s*rel="last"',link)
    return int(last.group(1)) if last else len(rows)
def public_repos(owner):
    all_repos=[]
    for page in range(1,21):
        rs,_=api("/users/"+urllib.parse.quote(owner)+"/repos?type=owner&per_page=100&page="+str(page))
        if not isinstance(rs,list):raise ValueError("unexpected GitHub response")
        all_repos+=rs
        if len(rs)<100: break
    else: raise RuntimeError("repo pagination cap reached")
    return [r for r in all_repos if r.get("private") is False and not r.get("fork") and not r.get("archived") and r["name"].lower()!=owner.lower() and r.get("size",0)>0]

def shorten(s,n): return s if len(s)<=n else s[:n-1]+"…"
def render(repos,out,rng,theme,owner):
    repos=sorted(repos,key=lambda r:(-r["size"],r["name"].lower()))[:4]
    if len(repos)!=4:raise ValueError("four eligible public repositories required; retaining last panel")
    total=sum(r["size"] for r in repos)
    tree=ET.parse(ROOT/"themes"/(theme+".svg"))
    root=tree.getroot()
    root.find("{"+NS+"}title").text=f"Selected public projects — {owner}"
    root.find("{"+NS+"}desc").text="Four biggest public repositories by GitHub repository size. Moving light pulses along each card outline. Rings show the share of storage within these four repositories, not skill or completeness."
    root.findall("{"+NS+"}text")[-1].text=owner.upper()[:25]
    groups=root.findall("{"+NS+"}g")
    assert len(groups)==4
    for i,(g,r) in enumerate(zip(groups,repos)):
        texts=g.findall("{"+NS+"}text")
        assert len(texts)==7
        name,desc,stack=r["name"],r.get("description") or "Public repository",r.get("language") or "Open source"
        share=r["size"]/total*100
        values=[shorten(r["name"],34),shorten(name,22),shorten(desc,35),shorten(stack,35),f"{r['commits']} {'commit' if r['commits']==1 else 'commits'}  ·  {r['size']/1024:.1f} MiB",f"{share:.0f}%","SIZE SHARE"]
        for el,value in zip(texts,values):el.text=value
        pulse=next(el for el in g if el.get("class")=="pulse")
        if theme=="carbon-ice":
            periods=(7.1,12.9,17.3,9.7); phases=(-1.7,-9.6,-4.1,-13.7); flicker=(3.9,6.7,8.3,4.7)
            pulse.set("style",f"--period:{periods[i]}s;--delay:{phases[i]}s;--flicker:{flicker[i]}s;--glimmer:lum-{i}")
        else:
            pulse.set("style",f"--period:{rng.uniform(6,12):.2f}s;--delay:{-rng.uniform(0,12):.2f}s;--flicker:{rng.uniform(2,5):.2f}s")
        ring=next(el for el in g if el.get("class")=="ring")
        ring.set("stroke-dasharray",f"{share:.2f} 100")
        ring.set("style",f"--share:{share:.2f}")
    out.parent.mkdir(parents=True,exist_ok=True)
    data=ET.tostring(root,encoding="utf-8",xml_declaration=False)
    ET.fromstring(data)
    # Write only a validated complete SVG, atomically.
    tmp=out.with_suffix(".tmp");tmp.write_bytes(data);tmp.replace(out)
    print("Selected:",", ".join(r["name"] for r in repos))
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--owner",default=os.environ.get("GITHUB_REPOSITORY_OWNER"))
    parser.add_argument("--theme",choices=["lava","champagne","petrol","midnight","amethyst","carbon-ice"],default="lava")
    parser.add_argument("--fixture",type=pathlib.Path)
    parser.add_argument("--out",type=pathlib.Path,default=ROOT/"assets/projects.svg")
    args=parser.parse_args()
    if not args.owner: parser.error("--owner is required outside GitHub Actions")
    if args.fixture:
        repos=json.loads(args.fixture.read_text(encoding="utf-8"))
        repos=[r for r in repos if r.get("private") is False and not r.get("fork") and not r.get("archived") and r["name"].lower()!=args.owner.lower() and r.get("size",0)>0]
    else:
        repos=sorted(public_repos(args.owner),key=lambda r:(-r["size"],r["name"].lower()))[:4]
        for r in repos:r["commits"]=commits(r)
    rng=random.Random(json.dumps([(r["name"],r["size"],r["commits"]) for r in sorted(repos,key=lambda r:r["name"])],sort_keys=True))
    render(repos,args.out,rng,args.theme,args.owner)
if __name__=="__main__": main()
