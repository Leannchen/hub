# 從 hub/index.html 產生 FTTT 版（不含學員進程交通進度）：fttt/index.html
# 修改總覽後執行：python3 build_fttt.py，再一起 commit、push。
import re, os

here = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(here, 'index.html'), encoding='utf-8').read()

def sub(old, new, text, regex=False):
    n = len(re.findall(old, text, flags=re.S)) if regex else text.count(old)
    assert n == 1, f'找不到或不只一處：{old[:40]}'
    return re.sub(old, lambda m: new, text, flags=re.S) if regex else text.replace(old, new)

# 標題與頭像
s = sub('<title>Leann 的網頁總覽</title>', '<title>FTTT 網頁總覽</title>', s)
s = sub('訓練中心生活、學員服事與實用工具的網頁總覽。', '訓練中心生活、服事交接與實用工具的網頁總覽。', s)
s = sub('<div class="avatar" aria-hidden="true">L</div>', '<img class="avatar logo" src="../icons/fttt-logo.png" alt="FTTT 全時間訓練標誌" width="112" height="112">', s)
s = sub('\n.avatar{width:100px', '\n.avatar.logo{display:block;object-fit:contain;background:#fff;padding:0}\n.avatar{width:100px', s)
s = sub('<meta name="theme-color"', '<link rel="icon" type="image/png" href="../icons/fttt-logo.png">\n<link rel="apple-touch-icon" href="../icons/fttt-logo.png">\n<meta name="theme-color"', s)
s = sub('<h1>Leann 的網頁</h1>', '<h1>FTTT</h1>', s)
s = sub('這裏彙整我目前公開的網頁與工具', '這裏彙整全時間訓練中心目前公開的網頁與工具', s)
s = re.sub(r'<meta name="claude:search"[^>]*>\n', '', s)

# 拿掉學員進程卡片、通關碼視窗與解鎖程式
s = sub(r"\n    \{ title:'學員進程交通進度'.*?\},", '', s, regex=True)
s = sub("title:'學員與服事'", "title:'服事交接'", s)
s = sub(r'\n  <dialog id="gate">.*?</dialog>\n', '\n', s, regex=True)
s = sub(r'\nconst GATE = \{[^\n]*\};', '', s, regex=True)
s = sub(r"\n(?:if \(main\.querySelector\('\.card\.locked'\)\) )?\{\n  const dlg = .*?\n\}\n(?=document\.getElementById\('chips'\))", '\n', s, regex=True)
# (通關碼說明已從 hub 拿掉)
s = sub('也能匯入學員進程的資料。', '也能匯入備份檔。', s)
assert '學員進程' not in s and 'GATE' not in s

# 圖示在上一層資料夾
s = s.replace("icon:'icons/", "icon:'../icons/")

os.makedirs(os.path.join(here, 'fttt'), exist_ok=True)
open(os.path.join(here, 'fttt', 'index.html'), 'w', encoding='utf-8').write(s)

# FTTT 自己的行事曆（資料和 Leann 的分開存，不會互相影響）
c = open(os.path.join(here, 'calendar', 'index.html'), encoding='utf-8').read()
c = sub("const LK='leann-calendar-v1';", "const LK='fttt-calendar-v1';", c)
c = sub("app:'leann-calendar'", "app:'fttt-calendar'", c)
c = sub("const SYNC_FROM='../fttt/calendar/timetables.json'", "const SYNC_FROM=''", c)  # FTTT 自己就是來源
c = sub('也可以匯入學員進程的備份檔，把裏面的行事曆和週課表帶進來。', '', c)
c = c.replace('href="../icons/', 'href="../../icons/')
c = sub("請選行事曆或學員進程的備份檔。", "請選行事曆的備份檔。", c)
tj = os.path.join(here, 'fttt', 'calendar', 'timetables.json')
if not os.path.exists(tj):  # FTTT 公布的週課表放這裏；Leann 的網頁畢業前會自動同步
    open(tj, 'w', encoding='utf-8').write('{}\n')
assert '學員進程' not in c
os.makedirs(os.path.join(here, 'fttt', 'calendar'), exist_ok=True)
open(os.path.join(here, 'fttt', 'calendar', 'index.html'), 'w', encoding='utf-8').write(c)
ev = os.path.join(here, 'fttt', 'calendar', 'events.json')
if not os.path.exists(ev):  # 第一次用同一份行程當起點，之後各自分開
    open(ev, 'w', encoding='utf-8').write(open(os.path.join(here, 'calendar', 'events.json'), encoding='utf-8').read())
print('ok')
