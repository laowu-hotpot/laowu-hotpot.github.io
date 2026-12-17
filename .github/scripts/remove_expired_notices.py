"""刪除已過期的公告：<li data-until="YYYY-MM-DD"> 過了結束日（台北時間）就從所有 HTML 移除"""
import glob, re, datetime

today = (datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))).strftime("%Y-%m-%d")
pat = re.compile(r'[ \t]*<li data-until="(\d{4}-\d{2}-\d{2})">.*?</li>\n?', re.S)
changed = 0
for f in glob.glob("**/*.html", recursive=True):
    t = open(f, encoding="utf-8").read()
    n = pat.sub(lambda m: "" if today > m.group(1) else m.group(0), t)
    if n != t:
        open(f, "w", encoding="utf-8").write(n)
        changed += 1
print(f"{today}: updated {changed} files")
