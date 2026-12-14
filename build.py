import io, json, tarfile, subprocess, pathlib, re, hashlib
from concurrent.futures import ThreadPoolExecutor

P = pathlib.Path
cfg = json.loads(P("pack.json").read_text())
files = json.loads(P("files.json").read_text())
index = {p["name"]:p for p in cfg["plugins"]}
sets = cfg["presets"]
assert len(index)==len(cfg["plugins"])==len(sets["all"])
assert sets["all"]==list(index)
assert set(files)=={n for n in index if index[n]["repo"].startswith("Very12345/")}
for n,p in index.items():
    assert p["spec"]==("github:"+p["repo"]+"#"+p["sha"] if "sha" in p else n+"@"+p["version"])
out = P("dist")
out.mkdir(exist_ok=True)
stamp = cfg["version"][:10].replace(".", "-")+"T00:00:00.000Z"

def fetch(name):
    item = index[name]
    assert re.fullmatch(r"Very12345/[\w.-]+", item["repo"])
    assert re.fullmatch("[a-f0-9]{40}",item["sha"])
    url = "https://codeload.github.com/{repo}/tar.gz/{sha}".format(**item)
    data = subprocess.check_output(["curl","-fsSL","--retry","3",url])
    result = {}
    with tarfile.open(fileobj=io.BytesIO(data),mode="r:gz") as src:
        for m in src:
            path = m.name.partition("/")[2]
            if path in files[name]:
                assert m.isfile() and ".." not in P(path).parts and not path.startswith("/")
                result[path] = (src.extractfile(m).read(),m.mode & 0o777)
    assert set(result)==set(files[name]),(name,set(files[name])-result.keys())
    pkg = json.loads(result["package.json"][0])
    assert (pkg["name"],pkg["version"])==(name,item["version"]),name
    print(name,pkg.get("dependencies",{}))
    return name,result

def add(tar,path,data,mode=0o644):
    info = tarfile.TarInfo(path)
    info.size = len(data)
    info.mode = mode
    tar.addfile(info,io.BytesIO(data))

with ThreadPoolExecutor(4) as pool:
    packages = dict(pool.map(fetch,files))
for key in ["maintainer"]:
    entries = []
    with tarfile.open(out/(key+".dshpack.tgz"),"w:gz",format=tarfile.USTAR_FORMAT) as tar:
        for name in sets["all"]:
            if name not in packages:
                continue
            root = "plugins/"+name.lstrip("@").replace("/","__")
            entry = {k:index[name][k] for k in ["name","version","title","description"]}
            entries.append(dict(entry,dir=root,enabled=True))
            for path,(data,mode) in packages[name].items():
                add(tar,root+"/"+path,data,mode)
        source = dict(dshVersion=cfg["harness"],dshName="@deepseek-ai/dsh",profile="desktop",platform="win32",arch="x64",node="24.22.3",electron=None,generatedAt=stamp)
        manifest = dict(format="dsh-quick-setup-pack",formatVersion=1,createdAt=stamp,source=source,plugins=entries)
        add(tar,"dsh-quick-setup-pack.json",json.dumps(manifest,ensure_ascii=False).encode())

for key,names in sets.items():
    lines = ["# dsh-quick-setup/plugins@1","# profile: desktop","# dsh: "+cfg["harness"]]
    lines.extend(index[n]["spec"] for n in names if "sha" not in index[n])
    (out/(key+".plugins.txt")).write_text("\n".join(lines)+"\n")
(out/"pack.json").write_bytes(P("pack.json").read_bytes())
(out/"SHA256SUMS").write_text("".join(hashlib.sha256(f.read_bytes()).hexdigest()+"  "+f.name+"\n" for f in sorted(out.iterdir()) if f.name!="SHA256SUMS"))
