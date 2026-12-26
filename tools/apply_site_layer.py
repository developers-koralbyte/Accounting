#!/usr/bin/env python3
"""Apply the December 2026 site layer to every Koral Advisory page.

Run from the repository root: python3 tools/apply_site_layer.py
Safe to run more than once: each step checks whether it already ran.
"""
import glob, html, re, sys

# Koralbyte Group pages keep their own look.
SKIP = {'koralbyte-group-home.html', 'koralbyte-ventures.html', 'koralbyte-about.html', 'koralbyte-advisory.html', 'koral-advisory-home.html'}

U = 'https://images.unsplash.com/photo-{}?auto=format&fit=crop&q=80&w=1200'
PHOTOS = {
    'formation': ('1562564055-71e051d33c19', 'Founder signing company incorporation documents'),
    'secretary': ('1468779036391-52341f60b55d', 'Stack of company records and statutory folders'),
    'accounting': ('1626266061368-46a8f578ddd6', 'Accountant working through the books with a calculator'),
    'tax': ('1554224154-26032ffc0d07', 'Tax forms, a calculator and receipts on a desk'),
    'payroll': ('1551836022-4c4c79ecde51', 'Two colleagues reviewing payroll at a desk'),
    'eor': ('1588196749597-9ff075ee6b5b', 'Video call with a team working in different countries'),
    'visa': ('1581553673739-c4906b5d0de8', 'Passport with visa stamps'),
    'audit': ('1628348068343-c6a848d2b6dd', 'Auditor reviewing financial statements'),
    'cfo': ('1431540015161-0bf868a2d407', 'Board room ready for a finance meeting'),
    'raise': ('1556761175-5973dc0f32e7', 'Founder presenting to investors'),
    'ecom': ('1587293852726-70cdb56c2866', 'Warehouse shelves stocked with e-commerce orders'),
    'saas': ('1551288049-bebda4e38f71', 'Revenue and metrics dashboard on a laptop'),
    'close': ('1579532582937-16c108930bf6', 'Printed financial spreadsheets for the month-end close'),
    'office': ('1497366811353-6870744d04b2', 'Modern serviced office space'),
    'valuation': ('1590283603385-17ffb3a7f29f', 'Financial charts used in a valuation'),
    'consult': ('1522071820081-009f0129c71c', 'Advisers and founders working together around laptops'),
    'team': ('1573164574572-cb89e39749b4', 'Finance team meeting around a conference table'),
    'news': ('1504711331083-9c895941bf81', 'Newspaper pages on a desk'),
    'malaysia': ('1566914447826-bf04e54bf1be', 'Kuala Lumpur skyline with the Petronas Twin Towers'),
    'indonesia': ('1679239108020-aca50acd5f00', 'Jakarta city skyline'),
    'uae': ('1512453979798-5ea266f8880c', 'Dubai skyline with the Burj Khalifa'),
    'united-states': ('1485871981521-5b1fd3805eee', 'New York City skyline'),
    'canada': ('1507992781348-310259076fe0', 'Toronto skyline with the CN Tower'),
}
RULES = [
    (r'visa|pass-|kitas|golden', 'visa'),
    (r'capital-raise|investor-readiness', 'raise'),
    (r'employer-of-record|peo-', 'eor'),
    (r'payroll', 'payroll'),
    (r'audit|due-diligence|agreed-upon', 'audit'),
    (r'tax|vat|monthly-compliance', 'tax'),
    (r'fractional-cfo|virtual-cfo|board-reporting|financial-strategy', 'cfo'),
    (r'shopify|marketplace|inventory', 'ecom'),
    (r'saas|revenue-recognition|kpi|netsuite', 'saas'),
    (r'month-end|receivable|cleanup', 'close'),
    (r'bookkeeping|accounting', 'accounting'),
    (r'virtual-office|serviced-office', 'office'),
    (r'valuation|feasibility', 'valuation'),
    (r'consult|advice', 'consult'),
    (r'secretary|licen|registered-agent|representative|pro-services', 'secretary'),
    (r'registration|incorporation|llc|setup|formation|pt-pma|local-pt|off-the-shelf|nominee', 'formation'),
]

def photo_key(name):
    m = re.match(r'koralbyte-advisory-(.+)\.html$', name)
    if m: return m.group(1)
    m = re.match(r'koral-advisory-tool-(malaysia|indonesia|uae)', name)
    if m: return m.group(1)
    if 'readiness' in name: return 'team'
    if name == 'koral-advisory-about.html': return 'consult'
    if name == 'koral-advisory-news.html': return 'news'
    if name.startswith('koral-advisory-news-'): return None  # articles keep their own pictures
    slug = re.sub(r'^koralbyte-(malaysia|indonesia|uae|us|canada)-', '', name)
    for pat, key in RULES:
        if re.search(pat, slug): return key
    return 'consult'

ACRONYMS = {'uae': 'UAE', 'us': 'US', 'cfo': 'CFO', 'pt': 'PT', 'pma': 'PMA', 'sst': 'SST', 'vat': 'VAT', 'kpi': 'KPI', 'kpis': 'KPIs', 'eor': 'EOR',
            'peo': 'PEO', 'kitas': 'KITAS', 'mdec': 'MDEC', 'llc': 'LLC', 'saas': 'SaaS', 'hr': 'HR', 'pro': 'PRO', 'kpmg': 'KPMG', 'pwc': 'PwC',
            'asean': 'ASEAN', 'ep': 'EP', 'rp': 'RP', 'sdn': 'Sdn', 'bhd': 'Bhd', 'netsuite': 'NetSuite', 'ar': 'AR', 'ap': 'AP', 'ssm': 'SSM'}
PROPER = {'malaysia', 'indonesia', 'canada', 'koral', 'advisory', 'jakarta', 'dubai', 'toronto', 'kuala', 'lumpur', 'shopify', 'united', 'states'}

def sentence(text):
    """Turn an all-caps label into sentence case, keeping names and acronyms."""
    raw = html.unescape(text).strip()
    parts = [p.strip() for p in re.split(r'\s*\u00b7\s*', raw) if p.strip()]
    out = []
    for i, part in enumerate(parts):
        words = re.split(r'(\s+|/|&|-)', part.lower())
        res = []
        first = True
        for w in words:
            if not w or w.isspace() or w in '/&-':
                res.append(w); continue
            if w in ACRONYMS: res.append(ACRONYMS[w])
            elif w in PROPER or first: res.append(w.capitalize())
            else: res.append(w)
            first = False
        s = ''.join(res)
        if 'Koral Advisory' not in s and s.lower().startswith('koral'): s = s
        out.append(s)
    joined = ', '.join(out)
    return html.escape(joined, quote=False).replace('&amp;amp;', '&amp;')

def fix_eyebrows(s):
    def rep(m):
        inner = m.group(2)
        if re.search(r'<[a-z]', inner): return m.group(0)
        letters = re.sub(r'&[a-z]+;|[^A-Za-z]', '', inner)
        if letters and letters.isupper() and len(letters) > 2:
            return m.group(1) + sentence(inner) + m.group(3)
        return m.group(0)
    return re.sub(r'(<div class="eyebrow[^"]*"[^>]*>)(.*?)(</div>)', rep, s, flags=re.S)

FOOTER = '''<footer class="ka-footer">
  <div class="wrap">
    <div class="ka-foot-top">
      <div class="ka-foot-brand">
        <img src="images/logo-koral-advisory-transparent.png" alt="Koral Advisory" width="1050" height="436">
        <p>Accounting firm offering company setup, bookkeeping, tax, payroll and fractional CFO services in Malaysia, Indonesia, the UAE, the US and Canada.</p>
        <p>Offices in Kuala Lumpur, Jakarta and Toronto. <a href="https://wa.me/60178769786">WhatsApp +60 17 876 9786</a></p>
      </div>
      <div class="ka-foot-col"><h4>Countries</h4>
        <a href="koralbyte-advisory-malaysia.html">Malaysia</a><a href="koralbyte-advisory-indonesia.html">Indonesia</a><a href="koralbyte-advisory-uae.html">UAE</a><a href="koralbyte-advisory-united-states.html">United States</a><a href="koralbyte-advisory-canada.html">Canada</a>
      </div>
      <div class="ka-foot-col"><h4>Popular services</h4>
        <a href="koralbyte-malaysia-company-registration.html">Company registration in Malaysia</a><a href="koralbyte-indonesia-foreign-investment-company-pt-pma.html">PT PMA setup in Indonesia</a><a href="koralbyte-uae-free-zone-company-setup.html">UAE free zone setup</a><a href="koralbyte-us-fractional-cfo-services.html">Fractional CFO in the US</a><a href="koralbyte-canada-month-end-close.html">Month-end close in Canada</a>
      </div>
      <div class="ka-foot-col"><h4>Company</h4>
        <a href="koral-advisory-about.html">About</a><a href="koral-advisory-news.html">News and insights</a><a href="koral-advisory-home.html#tools">Free tools</a><a href="koral-advisory-readiness-check.html">Finance Readiness Check</a><a href="#contact">Contact</a>
      </div>
    </div>
    <div class="ka-foot-bottom"><span>&copy; 2026 Koral Advisory. All rights reserved.</span><span>We reply to every enquiry within one business day.</span></div>
  </div>
</footer>
<div class="ka-bar"><div class="wrap"><span>Free plan and fixed quote, within one business day.</span><div class="ka-bar-btns"><a class="ka-bar-wa" href="https://wa.me/60178769786">WhatsApp</a><a class="ka-bar-quote" href="#contact">Get a free quote</a></div></div></div>'''

def apply(name, s):
    if 'css/koral-site.css' not in s:
        s = s.replace('</style>', '</style>\n<link rel="stylesheet" href="css/koral-site.css">', 1)
    if 'js/koral-site.js' not in s:
        s = s.replace('</body>', '<script src="js/koral-site.js" defer></script>\n</body>', 1)
    # Header: free tools link and two clear calls to action
    s = s.replace('<li><a href="#contact">Contact</a></li>', '<li><a href="koral-advisory-home.html#tools">Free tools</a></li>', 1)
    s = s.replace('<a href="#contact" class="btn filled">Talk to Us</a>', '<a href="https://wa.me/60178769786" class="btn nav-wa">WhatsApp us</a><a href="#contact" class="btn filled">Get a free quote</a>', 1)
    # Footer and bottom bar
    if 'ka-footer' not in s:
        s = re.sub(r'<footer>.*?</footer>', lambda m: FOOTER, s, count=1, flags=re.S)
    s = fix_eyebrows(s)
    # Hero photo
    key = photo_key(name)
    m = re.search(r'(<section class="hero">.*?<div class="wrap hero-inner)(">)(.*?)(\n?\s*</div>\s*</section>)', s, re.S)
    if m and key:
        pid, alt = PHOTOS[key]
        inner = m.group(3)
        img = '<img src="%s" alt="%s" loading="eager">' % (U.format(pid), alt)
        if 'svc-hero-photo' in inner:
            inner = re.sub(r'<div class="svc-hero-photo">.*?</div>', '<div class="svc-hero-photo">%s</div>' % img, inner, count=1, flags=re.S)
        else:
            inner = inner.rstrip() + '\n    <div class="svc-hero-photo">%s</div>' % img
        cls = m.group(2) if 'ka-has-photo' in m.group(1) else ' ka-has-photo">'
        s = s[:m.start()] + m.group(1) + cls + inner + m.group(4) + s[m.end():]
    return s

def main():
    changed = 0
    for name in sorted(glob.glob('*.html')):
        if name in SKIP: continue
        s = open(name, encoding='utf-8').read()
        t = apply(name, s)
        if t != s:
            open(name, 'w', encoding='utf-8').write(t); changed += 1
    print('updated', changed, 'pages')

if __name__ == '__main__':
    main()
