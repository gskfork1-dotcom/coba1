#!/usr/bin/env python3
"""
NexaGen — Landing Page Generator (CLI)
Hasilkan halaman landing AI/startup dalam satu perintah.
Contoh:
  python3 landing-gen.py --title "Nexa AI" --tagline "Cerdas, Cepat, Mudah" --accent "#6366f1" --out output.html
"""

import argparse
import html
import sys
from pathlib import Path

DEFAULT_SECTIONS = [
    {"id": "fitur", "title": "Fitur Unggulan", "eyebrow": "Apa yang bisa dilakukan"},
    {"id": "cara-kerja", "title": "Cara Kerja", "eyebrow": "Mulai dalam 3 langkah"},
    {"id": "harga", "title": "Paket Harga", "eyebrow": "Pilih yang cocok"},
]

CSS_TEMPLATE = """
:root{
  --bg:#050508;
  --card:#0f0f1a;
  --card-h:#171726;
  --border:#1e1e2e;
  --border-h:{accent};
  --text:#f8fafc;
  --muted:#94a3b8;
  --dim:#64748b;
  --accent:{accent};
  --accent2:{accent2};
  --accent3:{accent3};
  --grad:linear-gradient(135deg,{accent},{accent2},{accent3});
  --grad-text:linear-gradient(135deg,#818cf8,#c084fc,#67e8f9);
  --r:16px;
  --shadow:0 8px 32px rgba(0,0,0,.35);
  --shadow-lg:0 20px 60px rgba(0,0,0,.45);
}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  font-family:'Inter',-apple-system,BlinkMacSystemFont,sans-serif;
  background:var(--bg);color:var(--text);
  line-height:1.7;overflow-x:hidden;
}
body::before{
  content:'';position:fixed;top:-40%;left:-40%;
  width:180%;height:180%;
  background:
    radial-gradient(circle at 20% 30%,rgba(99,102,241,.12) 0,transparent 40%),
    radial-gradient(circle at 80% 70%,rgba(168,85,247,.10) 0,transparent 40%);
  z-index:-1;pointer-events:none;
}
.container{max-width:1160px;margin:0 auto;padding:0 24px}
.navbar{
  position:fixed;top:0;left:0;right:0;z-index:100;
  padding:18px 0;background:rgba(5,5,8,.7);
  backdrop-filter:blur(20px);border-bottom:1px solid var(--border);
}
.navbar .container{display:flex;justify-content:space-between;align-items:center}
.navbar .logo{
  font-family:'Space Grotesk',sans-serif;font-weight:800;font-size:1.25rem;
  background:var(--grad-text);-webkit-background-clip:text;
  -webkit-text-fill-color:transparent;text-decoration:none;
}
.navbar nav{display:flex;gap:32px}
.navbar nav a{
  color:var(--muted);text-decoration:none;font-size:.9rem;font-weight:500;
  transition:color .2s;
}
.navbar nav a:hover{color:var(--text)}
.btn-ghost{
  background:transparent;border:1px solid var(--border);color:var(--text);
  padding:10px 20px;border-radius:100px;font-weight:600;font-size:.85rem;
  text-decoration:none;transition:all .2s;
}
.btn-ghost:hover{border-color:var(--accent);color:var(--accent)}
.btn-primary{
  background:var(--grad);color:#fff;border:none;padding:10px 24px;
  border-radius:100px;font-weight:700;font-size:.85rem;text-decoration:none;
  box-shadow:0 4px 20px rgba(99,102,241,.3);transition:all .2s;
}
.btn-primary:hover{transform:translateY(-1px);filter:brightness(1.1)}
.hero{
  padding:140px 0 100px;text-align:center;
}
.hero-eyebrow{
  display:inline-flex;align-items:center;gap:8px;
  padding:6px 14px;background:rgba(99,102,241,.1);
  border:1px solid rgba(99,102,241,.25);border-radius:100px;
  color:var(--accent);font-size:.75rem;font-weight:700;
  text-transform:uppercase;letter-spacing:.1em;margin-bottom:24px;
}
.hero h1{
  font-family:'Space Grotesk',sans-serif;font-size:clamp(2.5rem,7vw,5rem);
  font-weight:800;line-height:1.05;letter-spacing:-.03em;margin-bottom:24px;
}
.hero h1 .gradient{
  background:var(--grad-text);-webkit-background-clip:text;
  -webkit-text-fill-color:transparent;
}
.hero p.subtitle{
  font-size:clamp(1rem,1.5vw,1.25rem);color:var(--muted);
  max-width:640px;margin:0 auto 40px;line-height:1.6;
}
.hero-visual{margin:60px auto 0;max-width:720px;position:relative}
.hero-visual img{
  width:100%;border-radius:24px;border:1px solid var(--border);
  box-shadow:var(--shadow-lg);display:block;
}
.hero-glow{
  position:absolute;inset:-20px;background:var(--grad);
  border-radius:24px;filter:blur(60px);opacity:.35;z-index:-1;
}
.hero-cta{
  display:flex;gap:16px;justify-content:center;flex-wrap:wrap;
}
.btn{
  display:inline-flex;align-items:center;gap:10px;
  padding:14px 28px;border-radius:12px;font-weight:700;font-size:.95rem;
  text-decoration:none;transition:all .25s;border:none;cursor:pointer;
}
.btn-primary{
  background:var(--grad);color:#fff;
  box-shadow:0 4px 20px rgba(99,102,241,.35);
}
.btn-primary:hover{transform:translateY(-2px);box-shadow:0 8px 30px rgba(99,102,241,.45)}
.btn-outline{
  background:var(--card);color:var(--text);border:1px solid var(--border);
}
.btn-outline:hover{border-color:var(--border-h);background:var(--card-h);transform:translateY(-2px)}
section{padding:110px 0}
.section-header{text-align:center;margin-bottom:80px}
.section-header .eyebrow{
  font-size:.8rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.15em;color:var(--accent);margin-bottom:14px;display:block;
}
.section-header h2{
  font-family:'Space Grotesk',sans-serif;font-size:clamp(1.8rem,4vw,2.75rem);
  font-weight:800;line-height:1.15;margin-bottom:16px;
}
.section-header p{color:var(--muted);max-width:600px;margin:0 auto;font-size:1.05rem}
.features{
  display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px;
}
.feature-card{
  background:var(--card);border:1px solid var(--border);
  border-radius:var(--r);padding:32px;transition:all .3s;
  position:relative;overflow:hidden;
}
.feature-card::before{
  content:'';position:absolute;top:0;left:0;right:0;height:1px;
  background:linear-gradient(90deg,transparent,var(--accent),transparent);
}
.feature-card:hover{border-color:var(--border-h);background:var(--card-h);transform:translateY(-4px)}
.feature-icon{
  width:48px;height:48px;background:rgba(99,102,241,.1);
  border:1px solid rgba(99,102,241,.2);border-radius:14px;
  display:flex;align-items:center;justify-content:center;
  color:var(--accent);font-size:1.5rem;margin-bottom:20px;
}
.feature-card h3{
  font-family:'Space Grotesk',sans-serif;font-size:1.2rem;font-weight:700;margin-bottom:12px;
}
.feature-card p{color:var(--muted);font-size:.95rem;line-height:1.6}
.stats{
  display:flex;gap:48px;justify-content:center;flex-wrap:wrap;margin-top:60px;
}
.stat-item{text-align:center}
.stat-item .num{
  font-family:'Space Grotesk',sans-serif;font-size:2.25rem;font-weight:800;
  background:var(--grad-text);-webkit-background-clip:text;
  -webkit-text-fill-color:transparent;line-height:1.1;
}
.stat-item .label{color:var(--muted);font-size:.9rem;margin-top:8px}
.steps{
  display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:32px;
}
.step{
  background:var(--card);border:1px solid var(--border);
  border-radius:var(--r);padding:36px 28px;position:relative;
}
.step-number{
  position:absolute;top:-14px;left:28px;background:var(--grad);
  width:36px;height:36px;border-radius:50%;display:flex;
  align-items:center;justify-content:center;color:#fff;font-weight:800;
  font-size:.9rem;box-shadow:0 4px 12px rgba(99,102,241,.4);
}
.step h3{
  font-family:'Space Grotesk',sans-serif;font-size:1.25rem;font-weight:700;
  margin:16px 0 10px;
}
.step p{color:var(--muted);font-size:.95rem;line-height:1.6}
.pricing{
  display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px;
}
.price-card{
  background:var(--card);border:1px solid var(--border);
  border-radius:20px;padding:40px 30px;position:relative;
  display:flex;flex-direction:column;
}
.price-card.popular{
  border-color:var(--accent);
  background:linear-gradient(180deg,rgba(99,102,241,.08),var(--card));
  box-shadow:var(--shadow-lg);
}
.popular-badge{
  position:absolute;top:-12px;left:50%;transform:translateX(-50%);
  background:var(--grad);color:#fff;font-size:.75rem;font-weight:800;
  padding:4px 14px;border-radius:100px;text-transform:uppercase;
  letter-spacing:.08em;
}
.price-card h3{
  font-family:'Space Grotesk',sans-serif;font-size:1.3rem;font-weight:700;margin-bottom:10px;
}
.price{
  font-size:2.75rem;font-weight:800;font-family:'Space Grotesk',sans-serif;
  margin-bottom:6px;line-height:1;
}
.price span{font-size:1rem;color:var(--muted);font-weight:400}
.price-card p{color:var(--muted);font-size:.95rem;margin-bottom:26px}
.features-list{list-style:none;margin-bottom:30px;flex:1}
.features-list li{
  color:var(--muted);font-size:.9rem;margin-bottom:12px;
  display:flex;align-items:center;gap:10px;
}
.features-list li::before{content:'✓';color:var(--accent3);font-weight:700;font-size:1rem}
.btn-full{
  width:100%;padding:14px;border-radius:12px;font-weight:700;
  text-align:center;text-decoration:none;transition:all .2s;
}
.btn-full.primary{background:var(--grad);color:#fff}
.btn-full.primary:hover{filter:brightness(1.1)}
.btn-full.secondary{
  background:transparent;border:1px solid var(--border);color:var(--text);
}
.btn-full.secondary:hover{border-color:var(--accent);color:var(--accent)}
.cta{
  background:radial-gradient(circle at 50% 0,rgba(99,102,241,.15),transparent 50%);
  border:1px solid var(--border);border-radius:28px;
  padding:80px 40px;text-align:center;
}
.cta h2{
  font-family:'Space Grotesk',sans-serif;font-size:clamp(1.8rem,4vw,2.75rem);
  font-weight:800;margin-bottom:16px;
}
.cta p{color:var(--muted);max-width:560px;margin:0 auto 32px;font-size:1.05rem}
footer{
  border-top:1px solid var(--border);padding:60px 0 40px;color:var(--muted);
}
.footer-grid{
  display:grid;grid-template-columns:2fr repeat(3,1fr);gap:40px;margin-bottom:40px;
}
.footer-brand{
  font-family:'Space Grotesk',sans-serif;font-weight:800;font-size:1.25rem;
  background:var(--grad-text);-webkit-background-clip:text;
  -webkit-text-fill-color:transparent;text-decoration:none;
}
.footer-desc{color:var(--muted);font-size:.9rem;margin-top:12px;line-height:1.6}
.footer-col h4{
  color:var(--text);font-size:.95rem;font-weight:700;margin-bottom:20px;
}
.footer-col ul{list-style:none}
.footer-col ul li{margin-bottom:12px}
.footer-col ul li a{
  color:var(--muted);text-decoration:none;font-size:.9rem;transition:color .2s;
}
.footer-col ul li a:hover{color:var(--text)}
.footer-bottom{
  display:flex;justify-content:space-between;align-items:center;
  padding-top:30px;border-top:1px solid var(--border);
  font-size:.85rem;color:var(--dim);
}
@media (max-width:768px){
  .navbar nav{display:none}
  .hero{padding-top:110px}
  .footer-grid{grid-template-columns:1fr 1fr;gap:30px}
  .footer-bottom{flex-direction:column;gap:12px;text-align:center}
}
"""

HTML_SHELL = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
{css}
</style>
</head>
<body>

<nav class="navbar">
  <div class="container">
    <a href="#" class="logo">{brand}<span style="color:var(--accent)">AI</span></a>
    <div class="nav-links">
      {nav_links}
    </div>
    <a href="#daftar" class="btn-ghost">Masuk</a>
    <a href="#daftar" class="btn-primary">Coba Gratis</a>
  </div>
</nav>

<section class="hero">
  <div class="container">
    <div class="hero-eyebrow"><span style="width:6px;height:6px;background:{accent3};border-radius:50%;display:inline-block"></span>{eyebrow}</div>
    <h1>{tagline} <span class="gradient">{highlight}</span></h1>
    <p class="subtitle">{subtitle}</p>
    <div class="hero-cta">
      <a href="#daftar" class="btn btn-primary">Mulai Gratis <span>→</span></a>
      <a href="#fitur" class="btn btn-outline">Lihat Fitur</a>
    </div>
    <div class="hero-visual">
      <div class="hero-glow"></div>
      <img src="{hero_img}" alt="{title} preview">
    </div>
  </div>
</section>

{sections_html}

<section id="daftar" class="cta">
  <div class="container">
    <h2>{cta_title}</h2>
    <p>{cta_sub}</p>
    <a href="#" class="btn btn-primary" style="padding:16px 32px;font-size:1rem">Daftar Sekarang Gratis</a>
  </div>
</section>

<footer>
  <div class="container">
    <div class="footer-grid">
      <div>
        <a href="#" class="footer-brand">{brand}<span style="color:var(--accent)">AI</span></a>
        <p class="footer-desc">{footer_desc}</p>
      </div>
      <div class="footer-col">
        <h4>Produk</h4>
        <ul>
          <li><a href="#">AI Copywriting</a></li>
          <li><a href="#">Desain Otomatis</a></li>
          <li><a href="#">Analisis Data</a></li>
          <li><a href="#">Chatbot Cerdas</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Perusahaan</h4>
        <ul>
          <li><a href="#">Tentang Kami</a></li>
          <li><a href="#">Karir</a></li>
          <li><a href="#">Blog</a></li>
          <li><a href="#">Kontak</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Hukum</h4>
        <ul>
          <li><a href="#">Kebijakan Privasi</a></li>
          <li><a href="#">Syarat Layanan</a></li>
          <li><a href="#">Cookie Policy</a></li>
          <li><a href="#">Lisensi</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2026 {brand} AI. All rights reserved.</span>
      <span>Dibuat dengan NexaGen 🦞</span>
    </div>
  </div>
</footer>

</body>
</html>
"""


def hex_to_rgb_approx(hex_color):
    """Very light helper; not strictly needed but keeps accent2/accent3 derivations simple."""
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def derive_palette(accent):
    """Buat accent2 & accent3 turunan dari accent utama."""
    r, g, b = hex_to_rgb_approx(accent)
    # accent2: ungu-ish, accent3: cyan-ish (fixed agar kontras tetap bagus)
    accent2 = "#a855f7"
    accent3 = "#22d3ee"
    return accent, accent2, accent3


def build_sections(sections, accent, accent2, accent3):
    html_parts = []
    for i, sec in enumerate(sections):
        sec_id = sec.get("id", f"section-{i}")
        sec_title = sec.get("title", "Section")
        sec_eyebrow = sec.get("eyebrow", "")
        sec_desc = sec.get("desc", "")

        if sec_id == "fitur":
            cards = sec.get("cards", [
                {"icon": "✍️", "title": "AI Copywriting", "text": "Hasilkan iklan, email, dan artikel berkualitas tinggi dalam hitungan detik."},
                {"icon": "🎨", "title": "Desain Otomatis", "text": "Buat visual, banner, dan presentasi profesional tanpa keterampilan desain."},
                {"icon": "📊", "title": "Analisis Data", "text": "Unggah data dan dapatkan insight, grafik, serta laporan otomatis."},
                {"icon": "🤖", "title": "Chatbot Cerdas", "text": "Asisten virtual 24/7 yang terintegrasi ke website dan aplikasi."},
            ])
            cards_html = ""
            for c in cards:
                cards_html += f"""
                <div class="feature-card">
                  <div class="feature-icon">{html.escape(c['icon'])}</div>
                  <h3>{html.escape(c['title'])}</h3>
                  <p>{html.escape(c['text'])}</p>
                </div>
                """
            html_parts.append(f"""
<section id="{sec_id}">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">{html.escape(sec_eyebrow)}</span>
      <h2>{html.escape(sec_title)}</h2>
      <p>{html.escape(sec_desc)}</p>
    </div>
    <div class="features">{cards_html}</div>
  </div>
</section>
""")
        elif sec_id == "cara-kerja":
            steps = sec.get("steps", [
                {"title": "Pilih Template", "text": "Pilih jenis konten atau fitur yang ingin kamu buat."},
                {"title": "Masukkan Ide", "text": "Ketikkan prompt atau unggah file data. AI memprosesnya dalam detik."},
                {"title": "Hasilkan & Unduh", "text": "Hasil siap pakai diedit langsung dan diunduh dalam berbagai format."},
            ])
            steps_html = ""
            for idx, s in enumerate(steps, 1):
                steps_html += f"""
                <div class="step">
                  <div class="step-number">{idx}</div>
                  <h3>{html.escape(s['title'])}</h3>
                  <p>{html.escape(s['text'])}</p>
                </div>
                """
            html_parts.append(f"""
<section id="{sec_id}">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">{html.escape(sec_eyebrow)}</span>
      <h2>{html.escape(sec_title)}</h2>
      <p>{html.escape(sec_desc)}</p>
    </div>
    <div class="steps">{steps_html}</div>
  </div>
</section>
""")
        elif sec_id == "harga":
            plans = sec.get("plans", [
                {"name": "Starter", "price": "Gratis", "period": "/bulan", "desc": "Cocok untuk individu.", "features": ["5.000 kata/bulan", "3 desain/bulan", "Export standar", "Komunitas support"], "btn": "Mulai Gratis", "popular": False},
                {"name": "Professional", "price": "Rp149.000", "period": "/bulan", "desc": "Untuk tim kecil.", "features": ["Tak terbatas kata", "Desain tak terbatas", "Export HD & vektor", "Email prioritas 24/7", "Integrasi API"], "btn": "Coba 14 Hari Gratis", "popular": True},
                {"name": "Enterprise", "price": "Kustom", "period": "/bulan", "desc": "Solusi skala besar.", "features": ["Semua fitur Professional", "Akun manajer dedikasi", "Keamanan enterprise", "SLA terjamin", "Training tim"], "btn": "Kontak Sales", "popular": False},
            ])
            plans_html = ""
            for p in plans:
                popular_class = " popular" if p["popular"] else ""
                badge = '<div class="popular-badge">Populer</div>' if p["popular"] else ""
                feats = "".join(f"<li>{html.escape(f)}</li>" for f in p["features"])
                plans_html += f"""
                <div class="price-card{popular_class}">
                  {badge}
                  <h3>{html.escape(p['name'])}</h3>
                  <div class="price">{html.escape(p['price'])}<span>{html.escape(p['period'])}</span></div>
                  <p>{html.escape(p['desc'])}</p>
                  <ul class="features-list">{feats}</ul>
                  <a href="#daftar" class="btn-full primary">{html.escape(p['btn'])}</a>
                </div>
                """
            html_parts.append(f"""
<section id="{sec_id}">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">{html.escape(sec_eyebrow)}</span>
      <h2>{html.escape(sec_title)}</h2>
      <p>{html.escape(sec_desc)}</p>
    </div>
    <div class="pricing">{plans_html}</div>
  </div>
</section>
""")
        else:
            # Generic section fallback
            html_parts.append(f"""
<section id="{sec_id}">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">{html.escape(sec_eyebrow)}</span>
      <h2>{html.escape(sec_title)}</h2>
      <p>{html.escape(sec_desc)}</p>
    </div>
  </div>
</section>
""")
    return "\n".join(html_parts)


def generate(args):
    accent, accent2, accent3 = derive_palette(args.accent)
    css = (CSS_TEMPLATE
           .replace("{accent}", accent)
           .replace("{accent2}", accent2)
           .replace("{accent3}", accent3))

    brand = html.escape(args.brand or args.title.split(" ")[0])
    title = html.escape(args.title)
    desc = html.escape(args.desc or f"{args.title} — Platform AI generasi berikutnya.")
    tagline = html.escape(args.tagline)
    highlight = html.escape(args.highlight or "lebih cerdas.")
    subtitle = html.escape(args.subtitle or "Semua yang kamu butuhkan dalam satu platform terintegrasi.")
    eyebrow = html.escape(args.eyebrow or "Versi Beta Terbaru")
    hero_img = args.hero_img or "https://images.unsplash.com/photo-1677442136019-21780ecad995?auto=format&fit=crop&w=1200&q=80"
    cta_title = html.escape(args.cta_title or "Siap mengubah cara kamu bekerja?")
    cta_sub = html.escape(args.cta_sub or "Gabung ribuan pengguna yang sudah meningkatkan produktivitas.")
    footer_desc = html.escape(args.footer_desc or "Platform AI generasi berikutnya untuk otomatisasi bisnis, konten, dan analisis data.")

    nav_links = ""
    for s in DEFAULT_SECTIONS:
        nav_links += f'<a href="#{s["id"]}">{html.escape(s["title"])}</a>'

    sections_html = build_sections(DEFAULT_SECTIONS, accent, accent2, accent3)

    html_out = HTML_SHELL.format(
        lang=args.lang or "id",
        title=title,
        desc=desc,
        css=css,
        brand=brand,
        nav_links=nav_links,
        accent=accent,
        accent3=accent3,
        eyebrow=eyebrow,
        tagline=tagline,
        highlight=highlight,
        subtitle=subtitle,
        hero_img=hero_img,
        sections_html=sections_html,
        cta_title=cta_title,
        cta_sub=cta_sub,
        footer_desc=footer_desc,
    )

    out_path = Path(args.out)
    out_path.write_text(html_out, encoding="utf-8")
    print(f"✅ Landing page berhasil dibuat: {out_path.resolve()}")
    print(f"🌐 Buka di browser: file://{out_path.resolve()}")


def main():
    parser = argparse.ArgumentParser(description="NexaGen — Landing Page Generator")
    parser.add_argument("--title", default="Nexa AI", help="Judul halaman")
    parser.add_argument("--brand", default="Nexa", help="Merek/brand singkat")
    parser.add_argument("--tagline", default="Kreasi konten dan otomatisasi bisnis", help="Tagline utama")
    parser.add_argument("--highlight", default="lebih cerdas.", help="Kata yang di-highlight gradient")
    parser.add_argument("--subtitle", default="Platform AI generasi berikutnya untuk menulis, merancang, dan menganalisis data.", help="Subtitle hero")
    parser.add_argument("--eyebrow", default="Versi Beta Terbaru", help="Eyebrow di atas hero")
    parser.add_argument("--accent", default="#6366f1", help="Warna aksen utama (hex)")
    parser.add_argument("--desc", default="", help="Meta description")
    parser.add_argument("--hero-img", default="", help="URL gambar hero")
    parser.add_argument("--cta-title", default="Siap mengubah cara kamu bekerja?", help="Judul CTA akhir")
    parser.add_argument("--cta-sub", default="Gabung ribuan pengguna yang sudah meningkatkan produktivitas.", help="Sub CTA akhir")
    parser.add_argument("--footer-desc", default="", help="Deskripsi footer")
    parser.add_argument("--lang", default="id", help="Kode bahasa HTML")
    parser.add_argument("--out", default="landing.html", help="File output HTML")
    args = parser.parse_args()
    generate(args)


if __name__ == "__main__":
    main()
