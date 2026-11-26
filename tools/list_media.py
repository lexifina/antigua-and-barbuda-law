"""List every PDF in laws.gov.ag's WordPress media library -> catalogue.json (id, date, title, url, parent post)."""
import os, sys, json, html, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import net
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out, page = [], 1
F = "id,date,modified,slug,title,source_url,mime_type,post"
while True:
    st, b, h = net.fetch(f"https://laws.gov.ag/wp-json/wp/v2/media?per_page=100&page={page}&orderby=id&order=asc&_fields={F}")
    if st != 200:
        print("HTTP", st, "page", page); break
    items = json.loads(b.decode("utf-8-sig"))
    for m in items:
        out.append(dict(id=m["id"], date=m["date"], modified=m.get("modified"), mime=m["mime_type"], post=m.get("post"),
                        title=html.unescape(m["title"]["rendered"]), url=m["source_url"]))
    tp = int(h.get("X-WP-TotalPages", h.get("x-wp-totalpages", 1)))
    print("page", page, "of", tp, len(out), flush=True)
    if page >= tp:
        break
    page += 1
json.dump(out, open(os.path.join(ROOT, "catalogue.json"), "w", encoding="utf8"), ensure_ascii=False, indent=0)
print("DONE", len(out))
