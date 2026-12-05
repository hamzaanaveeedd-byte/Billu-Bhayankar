import os,json,shutil
S="Billu Bhayankar";O="site"
shutil.rmtree(O,ignore_errors=True);os.makedirs(O+"/posts")
LOGO='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#29c4a9"/><text x="32" y="43" font-family="Open Sans,Arial" font-weight="800" font-size="30" text-anchor="middle" fill="#fff">BB</text></svg>'
open(O+"/logo.svg","w").write(LOGO)
CSS="""*{box-sizing:border-box}body{margin:0;font:15px/1.8 'Open Sans',Arial,sans-serif;color:#666;background:#f7f7f7}
a{color:#29c4a9;text-decoration:none}h1,h2,h3{color:#333;font-weight:800;line-height:1.3}
header{background:#2b2b2b}.w{max-width:1080px;margin:auto;padding:0 20px}
.top{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;padding:14px 0}
.brand{display:flex;align-items:center;gap:10px;color:#fff;font-size:24px;font-weight:800}.brand img{height:42px}
nav a{color:#fff;margin-left:22px;font-weight:600;font-size:14px;text-transform:uppercase}nav a:hover{color:#29c4a9}
main{padding:30px 0}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:24px}
.card,.page{background:#fff;border:1px solid #e8e8e8;padding:22px}.card .cat{color:#29c4a9;font-size:12px;font-weight:700;text-transform:uppercase}
.card h2{font-size:20px;margin:6px 0}.page{max-width:820px;margin:auto}.page h1{font-size:32px}
input,textarea{width:100%;padding:10px;margin:6px 0 14px;border:1px solid #ccc;font:inherit}button{background:#29c4a9;color:#fff;border:0;padding:12px 26px;font-weight:700;cursor:pointer}
footer{background:#2b2b2b;color:#aaa;padding:24px 0;text-align:center;font-size:13px}footer a{color:#fff;margin:0 8px}"""
open(O+"/style.css","w").write(CSS)
def page(t,body,p="",css="style.css"):
    nav="".join(f'<a href="{p}{h}">{n}</a>' for n,h in [("Home","index.html"),("Blog","blog.html"),("About","about.html"),("Contact","contact.html")])
    ft="".join(f'<a href="{p}{h}">{n}</a>' for n,h in [("Privacy Policy","privacy.html"),("Terms &amp; Conditions","terms.html")])
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} | {S}</title>
<link rel="icon" href="{p}logo.svg"><link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="{p}{css}"></head><body>
<header><div class="w top"><a class="brand" href="{p}index.html"><img src="{p}logo.svg" alt="">{S}</a><nav>{nav}</nav></div></header>
<main><div class="w">{body}</div></main><footer><div class="w">{ft}<p>© 2026 {S}. All rights reserved.</p></div></footer></body></html>'''
def w(n,t,b,p=""):open(f"{O}/{n}","w").write(page(t,b,p))
posts=json.load(open("posts.json"))
cards=""
for x in posts:
    body=f'<div class="page"><div class="cat card"><span class="cat">{x["cat"]}</span></div><h1>{x["title"]}</h1>'+"".join(f"<p>{q}</p>" for q in x["body"])+"</div>"
    w(f'posts/{x["slug"]}.html',x["title"],body,"../")
    cards+=f'<div class="card"><span class="cat">{x["cat"]}</span><h2><a href="posts/{x["slug"]}.html">{x["title"]}</a></h2><p>{x["body"][0][:140]}…</p></div>'
w("index.html","Home",f'<h1>Latest Posts</h1><div class="grid">{cards}</div>')
w("blog.html","Blog",f'<h1>Blog</h1><div class="grid">{cards}</div>')
w("about.html","About Us",f'<div class="page"><h1>About Us</h1><p>{S} is a blog about everyday life, money, tech, health and travel, written in a simple, no-nonsense voice.</p><p>Our goal is practical, honest articles you can use today.</p></div>')
w("contact.html","Contact Us",'<div class="page"><h1>Contact Us</h1><p>Email: <a href="mailto:contact@example.com">contact@example.com</a></p><form action="https://formspree.io/f/YOUR_ID" method="POST"><label>Name</label><input name="name" required><label>Email</label><input type="email" name="email" required><label>Message</label><textarea name="message" rows="6" required></textarea><button>Send</button></form></div>')
w("privacy.html","Privacy Policy",f'<div class="page"><h1>Privacy Policy</h1><p>{S} respects your privacy. We collect only information you submit through the contact form (name, email, message) and standard analytics data such as pages visited.</p><h3>Cookies</h3><p>We may use cookies to improve your experience and to serve ads through third-party networks such as Google AdSense.</p><h3>Third parties</h3><p>We do not sell your personal data. Third-party services may collect data under their own policies.</p><h3>Your rights</h3><p>You may request deletion of your data by emailing us.</p></div>')
w("terms.html","Terms &amp; Conditions",f'<div class="page"><h1>Terms &amp; Conditions</h1><p>By using {S} you agree to these terms.</p><h3>Content</h3><p>All content is for general information only and is not professional advice.</p><h3>Intellectual property</h3><p>Content may not be copied or republished without permission.</p><h3>Liability</h3><p>We are not liable for any loss arising from use of this site.</p><h3>Changes</h3><p>We may update these terms at any time.</p></div>')
open(O+"/vercel.json","w").write('{"cleanUrls":false}')
open(O+"/README.md","w").write("# Billu Bhayankar\nStatic site. Import repo in Vercel, Framework: Other, no build command.\nAdd posts: edit posts.json, run `python3 gen.py`.\n")
shutil.copy("gen.py",O);shutil.copy("posts.json",O)
