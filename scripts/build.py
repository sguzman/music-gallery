#!/usr/bin/env python3
from pathlib import Path
import json, html

ROOT=Path(__file__).resolve().parents[1]
SONGS=ROOT/"data/songs"
TEMPLATE=(ROOT/"templates/song.html").read_text(encoding="utf-8")

def load_full(song):
    full=song.get("fullVersion",{})
    if full.get("status")!="available":
        return full
    if full.get("artifactPath") and not full.get("tracks"):
        artifact=json.loads((ROOT/full["artifactPath"]).read_text(encoding="utf-8"))
        full={**artifact,**full,"musical":{**artifact.get("musical",{}),**full.get("musical",{})},"provenance":{**artifact.get("provenance",{}),**full.get("provenance",{})}}
    if not full.get("tracks"):
        raise ValueError(f"{song['slug']}: available arrangement has no tracks")
    return full

def summary(song, full):
    i,o,p,t=song["identity"],song["origin"],song["presentation"],song.get("taxonomy",{})
    m=full["musical"]
    terms=[i["title"],i["displayTitle"],i["composer"]["name"],o.get("category"),o.get("era"),o.get("sourceMedium"),o.get("franchise"),o.get("originalKey"),m.get("meter"),*i.get("aliases",[]),*t.get("genres",[]),*t.get("moods",[]),*t.get("tags",[])]
    return {"slug":song["slug"],"title":i["title"],"displayTitle":i["displayTitle"],"composer":i["composer"]["name"],"description":full.get("label",p["description"]),"accent":p["accent"],"category":o["category"],"era":o["era"],"year":o.get("year"),"sourceMedium":o.get("sourceMedium"),"franchise":o.get("franchise"),"meter":m.get("meter"),"defaultBpm":m.get("defaultBpm"),"trackCount":len(full["tracks"]),"moods":t.get("moods",[]),"genres":t.get("genres",[]),"tags":t.get("tags",[]),"hasFullRendition": True,"searchText":" ".join(str(x) for x in terms if x).lower(),"href":f"songs/{song['slug']}/"}

def wrapper(song):
    i,o=song["identity"],song["origin"]
    description=song.get("fullVersion",{}).get("label",i["displayTitle"])
    jsonld={"@context":"https://schema.org","@type":"MusicComposition","name":i["title"],"composer":{"@type":"Person","name":i["composer"]["name"]},"description":description}
    return (TEMPLATE.replace("{{PAGE_TITLE}}",html.escape(i["displayTitle"]+" — Music Gallery",quote=True)).replace("{{DESCRIPTION}}",html.escape(description,quote=True)).replace("{{DISPLAY_TITLE}}",html.escape(i["displayTitle"],quote=True)).replace("{{COMPOSER}}",html.escape(i["composer"]["name"],quote=True)).replace("{{SLUG}}",song["slug"]).replace("{{JSON_LD}}",json.dumps(jsonld,ensure_ascii=False).replace("</","<\\/")))

def main():
    catalog=[]
    for path in sorted(SONGS.glob("*.json")):
        song=json.loads(path.read_text(encoding="utf-8"))
        full=load_full(song)
        if full.get("status")=="available": catalog.append(summary(song,full))
        out=ROOT/"songs"/song["slug"]/"index.html"
        out.parent.mkdir(parents=True,exist_ok=True)
        out.write_text(wrapper(song),encoding="utf-8")
    (ROOT/"data/catalog.json").write_text(json.dumps({"schemaVersion":"2.0.0","songs":catalog},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"Built {len(catalog)} complete MIDI arrangements.")

if __name__=="__main__":
    main()
