import sys
from playwright.sync_api import sync_playwright
W = "file:///C:/gvt-android/wow/"
CSS = """
*{box-sizing:border-box;margin:0;font-family:'Segoe UI',Arial,sans-serif}
body{width:1080px;height:1920px;overflow:hidden;background:linear-gradient(180deg,#e4daf3 0%,#d3c4ec 30%,#5b3a94 75%,#2a1250 100%);position:relative}
.badge{position:absolute;left:70px;top:70px;width:120px;height:120px;border-radius:30px;background:linear-gradient(135deg,#ff3d8b,#c2185b);display:flex;align-items:center;justify-content:center;box-shadow:0 12px 30px rgba(194,24,91,.4)}
.badge svg{width:70px;height:70px;fill:#fff}
h1{position:absolute;left:70px;top:225px;width:940px;font-size:88px;line-height:1.08;color:#1d0b45;font-weight:800;letter-spacing:-1px}
h1 em{font-style:normal;color:#d81b7a}
.logo{position:absolute;right:70px;top:90px;font-size:44px;font-weight:800;color:#3b1a7a}
.phone{position:absolute;left:150px;top:640px;width:780px;height:1400px;background:#12062b;border-radius:90px;padding:18px;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.scr{width:100%;height:100%;border-radius:74px;overflow:hidden;background:#f3effa;position:relative}
.top{background:linear-gradient(180deg,#2a1060,#3b1a7a);color:#fff;padding:46px 40px 28px}
.top .r1{font-size:34px;font-weight:700}.top .r2{font-size:26px;opacity:.8;margin-top:6px}
.chips{display:flex;gap:14px;margin-top:26px}
.chip{border:2px solid #8a6bd0;border-radius:16px;padding:10px 20px;font-size:25px;color:#fff;font-weight:600}
.chip.on{background:#fff;color:#2a1060}
.card{background:#fff;margin:26px 28px 0;border-radius:28px;box-shadow:0 4px 14px rgba(40,10,90,.12);overflow:hidden}
.tag{display:inline-block;background:#d9f7e6;color:#0a7a3c;font-weight:700;font-size:22px;padding:4px 14px;border-radius:8px}
.price{font-size:50px;font-weight:800;color:#1d0b45}
.btn{background:linear-gradient(90deg,#d81b7a,#7a2ccf);color:#fff;font-weight:700;font-size:28px;padding:16px 30px;border-radius:18px}
.sub{font-size:24px;color:#6b5f85}
.fl{padding:26px 30px}
.row{display:flex;align-items:center;justify-content:space-between}
.hot{display:flex}.hot .img{width:300px;height:250px;background-size:cover;background-position:center}
.hot .tx{padding:20px 24px;flex:1;display:flex;flex-direction:column;justify-content:space-between}
.name{font-size:30px;font-weight:700;color:#1d0b45;line-height:1.2}
.stars{color:#f5a623;font-size:28px}
.pill{position:absolute;background:#fff;border-radius:40px;padding:10px 22px;font-weight:800;font-size:30px;color:#1d0b45;box-shadow:0 6px 16px rgba(0,0,0,.3);border:3px solid #d81b7a}
"""
IC = {
 "plane": '<svg viewBox="0 0 24 24"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>',
 "bed": '<svg viewBox="0 0 24 24"><path d="M3 7v11h2v-3h14v3h2v-8a3 3 0 0 0-3-3h-8v5H5V7zm4 4a2 2 0 1 0 0-.01z"/></svg>',
 "car": '<svg viewBox="0 0 24 24"><path d="M18.9 6a2 2 0 0 0-1.9-1.4H7A2 2 0 0 0 5.1 6L3 12v8h2v-2h14v2h2v-8zM7 16a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zm10 0a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zM5.8 11l1.2-4h10l1.2 4z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z"/></svg>',
 "bell": '<svg viewBox="0 0 24 24"><path d="M12 22a2.5 2.5 0 0 0 2.5-2.5h-5A2.5 2.5 0 0 0 12 22zm7-6v-5c0-3.1-1.6-5.6-4.5-6.3V4a2.5 2.5 0 0 0-5 0v.7C6.6 5.4 5 7.9 5 11v5l-2 2v1h18v-1z"/></svg>',
}
def page(icon, cap, body, top):
    return f"<style>{CSS}</style><div class=logo>GoVeTrip</div><div class=badge>{IC[icon]}</div><h1>{cap}</h1><div class=phone><div class=scr>{top}{body}</div></div>"

def flight(airline, t1, t2, dur, price, tag=""):
    return f"""<div class=card><div class=fl>{('<span class=tag>'+tag+'</span>') if tag else ''}
<div class=row style="margin-top:12px"><div><div class=price style="font-size:34px">{t1} &nbsp;—&nbsp; {t2}</div><div class=sub style="margin-top:6px">HEL – CDG · {dur} · {airline}</div></div>
<div style="text-align:right"><div class=price>{price}</div><div class=sub>one way</div></div></div></div></div>"""

def hotel(img, name, stars, score, price, tag):
    return f"""<div class=card><div class=hot><div class=img style="background-image:url({W}{img})"></div><div class=tx>
<div><span class=tag>{tag}</span><div class=name style="margin-top:8px">{name}</div><div class=stars>{stars} <span class=sub>{score}</span></div></div>
<div class=row><div><div class=price style="font-size:44px">{price}</div><div class=sub>per night</div></div><div class=btn>View deal</div></div></div></div></div>"""

def car(name, cls, price, tag):
    return f"""<div class=card><div class=fl><div class=row><span class=tag>{tag}</span><span class=sub>Free cancellation</span></div>
<div class=row style="margin-top:6px"><div style="width:300px;height:170px;fill:#7a2ccf">
<svg viewBox="0 0 24 24" style="width:300px;height:170px"><path d="M18.9 6a2 2 0 0 0-1.9-1.4H7A2 2 0 0 0 5.1 6L3 12v8h2v-2h14v2h2v-8zM7 16a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zm10 0a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zM5.8 11l1.2-4h10l1.2 4z"/></svg></div>
<div style="text-align:right"><div class=name>{name}</div><div class=sub>{cls} · 5 seats · 2 bags</div><div class=price style="margin-top:10px">{price}</div><div class=sub>per day</div></div></div></div></div>"""

def dest(img, name, price, sub):
    return f"""<div style="position:relative;width:330px;height:420px;border-radius:28px;overflow:hidden;background:url({W}{img}) center/cover;box-shadow:0 4px 14px rgba(40,10,90,.2)">
<div style="position:absolute;inset:auto 0 0 0;padding:20px 22px;background:linear-gradient(0deg,rgba(20,5,50,.9),transparent);color:#fff"><div style="font-size:34px;font-weight:800">{name}</div><div style="font-size:23px;opacity:.9">{sub}</div></div>
<div style="position:absolute;top:18px;right:18px;background:#fff;border-radius:20px;padding:8px 18px;font-weight:800;font-size:32px;color:#d81b7a">{price}</div></div>"""

top_fl = '<div class=top><div class=r1>Helsinki (HEL) → Paris (CDG)</div><div class=r2>Round trip · 1 adult · Economy</div><div class=chips><div class="chip on">Best</div><div class=chip>Cheapest</div><div class=chip>Fastest</div></div></div>'
top_ho = '<div class=top><div class=r1>Lisbon, Portugal</div><div class=r2>3 nights · 2 adults</div><div class=chips><div class="chip on">Recommended</div><div class=chip>Price</div><div class=chip>Rating</div></div></div>'
top_ca = '<div class=top><div class=r1>Barcelona Airport (BCN)</div><div class=r2>7 days · pick-up today</div><div class=chips><div class="chip on">Best deal</div><div class=chip>Price</div><div class=chip>Size</div></div></div>'
top_de = '<div class=top><div class=r1>Flights from Helsinki</div><div class=r2>Anywhere · cheapest first</div><div class=chips><div class="chip on">Price</div><div class=chip>Days</div><div class=chip>Themes</div></div></div>'

s1 = page("plane", "Compare flights from <em>hundreds of sites</em>",
  flight("Finnair", "07:15", "09:40", "3h 25m", "€149", "Cheapest") + flight("Norwegian", "10:30", "12:55", "3h 25m", "€156", "") +
  flight("SAS", "13:45", "16:20", "3h 35m", "€171", "") + flight("Lufthansa", "17:05", "19:40", "3h 35m", "€189", ""), top_fl)
s2 = page("bed", "Hotels &amp; stays at <em>the best prices</em>",
  hotel("bali.jpg", "Seaview Boutique Hotel", "★★★★★", "9.1 Superb", "€84", "Top pick") +
  hotel("santorini.jpg", "Whitewash Suites", "★★★★", "8.8 Excellent", "€112", "Free cancel") +
  hotel("bangkok.jpg", "Skyline Central Hotel", "★★★★", "8.6 Very good", "€68", "Best price") +
  hotel("beach.jpg", "Palm Beach Resort", "★★★★★", "9.0 Superb", "€139", ""), top_ho)
s3 = page("car", "Car rental deals, <em>prices upfront</em>",
  car("Fiat 500", "Mini", "€24", "Best deal") + car("VW Golf", "Compact", "€31", "Popular") +
  car("Toyota Yaris", "Economy", "€27", "") + car("Skoda Octavia", "Estate", "€39", ""), top_ca)
s4 = page("pin", "Find trips that fit <em>your budget</em>",
  f"""<div style="display:flex;flex-wrap:wrap;gap:24px;padding:28px">{dest("alps.jpg","Alps","€128","Winter escape")}{dest("santorini.jpg","Santorini","€199","Island getaway")}{dest("bangkok.jpg","Bangkok","€449","Flights + 3 nights")}{dest("beach.jpg","Beach","€99","Weekend escape")}</div>""", top_de)
s5 = page("bell", "Price alerts <em>straight to your inbox</em>",
  """<div style="padding:60px 40px;background:linear-gradient(180deg,#f3effa,#e4daf3);height:100%">
<div class=card style="margin:0 0 30px"><div class=fl><div class=row><b style="font-size:34px;color:#d81b7a">GoVeTrip price alert</b><span class=sub>now</span></div>
<div class=name style="font-size:40px;margin-top:14px">Price drop! Helsinki → Paris</div><div class=row style="margin-top:16px"><div><span class=sub style="text-decoration:line-through;font-size:34px">€199</span> <span class=price style="color:#0a7a3c;font-size:72px">€149</span></div><span class=tag style="font-size:34px;padding:10px 20px">-25%</span></div></div></div>
<div class=card style="margin:0 0 30px"><div class=fl><div class=row><b style="font-size:34px;color:#d81b7a">GoVeTrip price alert</b><span class=sub>2 h ago</span></div>
<div class=name style="font-size:40px;margin-top:14px">Lisbon apartments from €84/night</div><div class=sub style="font-size:30px;margin-top:10px">Cheaper than last week</div></div></div>
<div class=card style="margin:0"><div class=fl><div class=row><b style="font-size:34px;color:#d81b7a">GoVeTrip price alert</b><span class=sub>yesterday</span></div>
<div class=name style="font-size:40px;margin-top:14px">Stockholm flights from €128</div><div class=sub style="font-size:30px;margin-top:10px">Direct flights</div></div></div></div>""", "")
for h in (s1, s2, s3, s4, s5):
    pass
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge")
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for i, h in enumerate((s1, s2, s3, s4, s5), 1):
        open(rf"C:\gvt-android\store\_t.html", "w", encoding="utf-8").write(h)
        pg.goto(r"file:///C:/gvt-android/store/_t.html")
        pg.wait_for_timeout(500)
        pg.screenshot(path=rf"C:\gvt-android\store\v2_{i}.png")
    b.close()
from PIL import Image
c = Image.new("RGB", (5 * 324, 576))
for i in range(5):
    c.paste(Image.open(rf"C:\gvt-android\store\v2_{i+1}.png").resize((324, 576)), (i * 324, 0))
c.save(r"C:\gvt-android\sec\v2.png")
print("ok")
