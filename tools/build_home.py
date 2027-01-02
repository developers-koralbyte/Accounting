#!/usr/bin/env python3
"""Build koral-advisory-home.html from the December 2026 homepage design.

Run from the repository root after tools/apply_site_layer.py:
    python3 tools/build_home.py
It reuses the shared header, base styles, WhatsApp button and page script from
the Malaysia company registration page so every page stays in step.
"""
import html, json, re

SRC = 'koralbyte-malaysia-company-registration.html'
src = open(SRC, encoding='utf-8').read()
base_css = re.search(r'<style>.*?</style>', src, re.S).group(0)
header = re.search(r'<header>.*?</header>', src, re.S).group(0)
wa_float = re.search(r'<a href="https://wa.me/60178769786" class="whatsapp-float".*?</a>', src, re.S).group(0)
page_js = [m.group(0) for m in re.finditer(r'<script>.*?</script>', src, re.S)][0]
footer = re.search(r'<footer class="ka-footer">.*?</footer>\s*<div class="ka-bar">.*?</div></div></div>', src, re.S).group(0)

U = 'https://images.unsplash.com/photo-{}?auto=format&fit=crop&q=80&w={}'
e = lambda t: html.escape(t, quote=True)

OPTIONS = [
    ('setup', 'Set up a company', 'Sdn Bhd, PT PMA, UAE, Delaware LLC or Canada', 'Get my setup plan'),
    ('books', 'Fix or take over my books', 'Catch up, clean up and close every month', 'Get my accounting plan'),
    ('comply', 'Stay compliant', 'Tax filings, returns and annual deadlines', 'Get my compliance plan'),
    ('people', 'Hire and move people', 'Payroll, Employer of Record and work visas', 'Get my hiring plan'),
    ('cfo', 'Get a fractional CFO', 'Forecasts, fundraising and board reporting', 'Get my CFO plan'),
]
PROMISES = ['A plan and fixed quote within one business day', 'One team across five countries', 'Month to month, no long-term contract', 'You speak to an accountant, never a call centre']
TOOLS = ['Zoho', 'Xero', 'QuickBooks', 'NetSuite', 'Sage', 'Shopify', 'Stripe', 'Amazon Seller Central', 'Gusto', 'HubSpot']
FREE_TOOLS = [
    ('Indonesia', 'Company Structure Finder', 'Structure Finder', 'Five questions on ownership, activity and timing point you to the structure that fits.', ['PT PMA', 'Local PT', 'Off-the-shelf', 'Representative office'], '1679239108020-aca50acd5f00', 'koral-advisory-tool-indonesia-company-structure.html'),
    ('UAE', 'Setup Route Finder', 'Route Finder', 'Five questions on activity, customers, office, visas and ownership point you to the right route.', ['Mainland', 'Free zone', 'Offshore'], '1512453979798-5ea266f8880c', 'koral-advisory-tool-uae-setup-route.html'),
    ('Malaysia', 'Pass Finder', 'Pass Finder', 'Six questions check each pass against the published minimum criteria. An honest read, not a guarantee.', ['EP via MDEC', 'Standard EP', 'RP-Talent'], '1566914447826-bf04e54bf1be', 'koral-advisory-tool-malaysia-pass-finder.html'),
]
PAINS = [
    ('Your books are months behind', 'We catch up the backlog first. After that your books close every month, in the software you already use.'),
    ('You are not sure which filings are due', 'We map every deadline for your company and file each return before it is due. You stop finding out from a penalty letter.'),
    ('You are opening in a new country', 'We pick the right entity with you, then handle registration, the bank account and payroll, so you can start trading sooner.'),
]
PATHS = [
    ('setup', 'Set up and comply', 'Company registration, tax, payroll and visas', 'Set up correctly and never miss a deadline',
     'We register your company, keep the statutory records, file the returns and run payroll, so nothing lands on your desk as a penalty notice.', 'Get a setup quote', [
        ('Company registration', 'Sdn Bhd in Malaysia, PT PMA in Indonesia, UAE free zone or mainland, Delaware LLC, Canadian incorporation.', 'koralbyte-malaysia-company-registration.html'),
        ('Company secretary and licences', 'Statutory records, resolutions, annual returns and business licences.', 'koralbyte-malaysia-company-secretary.html'),
        ('Tax compliance', 'Corporate tax, SST, PPN and VAT returns in Malaysia, Indonesia and the UAE.', 'koralbyte-malaysia-tax-compliance.html'),
        ('Payroll and Employer of Record', 'Monthly payroll and statutory contributions, or hire before you have an entity.', 'koralbyte-malaysia-payroll-outsourcing.html'),
        ('Visas and immigration', 'Employment Pass, Residence Pass Talent, Investor KITAS and UAE Golden Visa.', 'koralbyte-malaysia-employment-pass-mdec.html'),
        ('Audit support', 'Schedules, reconciliations and auditor queries, handled for you.', 'koralbyte-uae-statutory-audit.html')]),
    ('grow', 'Run and grow', 'Bookkeeping, reporting and fractional CFO', 'Know your numbers every month, in every country',
     'We close your books on time, build reports you actually use and give you a fractional CFO when the decisions get bigger.', 'Get an accounting quote', [
        ('Bookkeeping and monthly close', 'Reconciled accounts in Zoho, Xero, QuickBooks or NetSuite, closed every month.', 'koralbyte-malaysia-bookkeeping-accounting-compliance.html'),
        ('Management reporting', 'Profit, cash and KPIs for each entity and for the group.', 'koralbyte-us-kpi-management-reporting.html'),
        ('Fractional CFO', 'Budgets, forecasts, fundraising support, investor and lender reporting.', 'koralbyte-malaysia-fractional-cfo-services.html'),
        ('E-commerce and SaaS accounting', 'Shopify, Amazon and subscription revenue for US and Canadian companies.', 'koralbyte-us-shopify-marketplace-accounting.html'),
        ('Cash flow and board reporting', 'Forecasts and board packs, so you see a cash shortfall before it happens.', 'koralbyte-us-financial-strategy-board-reporting.html'),
        ('Financial cleanup', 'Months of messy books put right, so you can file, raise or sell with confidence.', 'koralbyte-us-financial-cleanup-catch-up-bookkeeping.html')]),
]
COUNTRIES = [
    ('Malaysia', 'Sdn Bhd registration\nAccounting and SST\nEmployment Pass via MDEC', '1566914447826-bf04e54bf1be', 'Kuala Lumpur skyline with the Petronas Twin Towers', 'koralbyte-advisory-malaysia.html'),
    ('Indonesia', 'PT PMA setup\nMonthly tax compliance\nInvestor KITAS', '1679239108020-aca50acd5f00', 'Jakarta city skyline', 'koralbyte-advisory-indonesia.html'),
    ('UAE', 'Free zone and mainland setup\nVAT and corporate tax\nGolden Visa', '1512453979798-5ea266f8880c', 'Dubai skyline with the Burj Khalifa', 'koralbyte-advisory-uae.html'),
    ('United States', 'Delaware and LLC setup\nE-commerce and SaaS accounting\nFractional CFO', '1485871981521-5b1fd3805eee', 'New York City skyline', 'koralbyte-advisory-united-states.html'),
    ('Canada', 'Federal and provincial incorporation\nBookkeeping and monthly close\nFractional CFO', '1507992781348-310259076fe0', 'Toronto skyline with the CN Tower', 'koralbyte-advisory-canada.html'),
]
STEPS = [
    ('Tell us what you need', 'Use the form or WhatsApp. It takes two minutes.'),
    ('Get a plan and a quote', 'Within one business day: what to do first and a fixed price.'),
    ('We take over', 'We collect your documents and set up access to your software.'),
    ('You get monthly reports', 'Books closed, filings done and a clear report every month.'),
]
AREAS = [
    ('Compliance', 72, 'Most filings are on time. Two statutory items are close to their deadline.', [('Annual return due in 21 days', 'Fix first'), ('Beneficial ownership register not updated', 'Fix first'), ('SST registration threshold to monitor', 'Watch')]),
    ('Books', 58, 'Bank accounts reconcile, but three months of supplier bills are not coded.', [('Three months of uncoded bills', 'Fix first'), ('Intercompany balances do not agree', 'Fix next'), ('No month-end checklist', 'Fix next')]),
    ('Tax', 81, 'Returns are filed. Estimates have not been revised this year.', [('Tax estimate not revised', 'Fix next'), ('Withholding on foreign services to review', 'Watch'), ('Capital allowance schedule up to date', 'On track')]),
    ('Controls', 64, 'Payments need one approval only, and access to the bank is shared.', [('Single approver on payments', 'Fix first'), ('Shared bank login', 'Fix first'), ('Expense policy in place', 'On track')]),
    ('Cash', 49, 'No forecast. Cash is checked by looking at the bank balance.', [('No 13-week cash forecast', 'Fix first'), ('Customer collections not tracked', 'Fix next'), ('Payment terms not reviewed', 'Watch')]),
    ('Raise ready', 55, 'Reports exist, but not in the shape an investor or lender asks for.', [('No monthly investor pack', 'Fix next'), ('Financial model out of date', 'Fix next'), ('Cap table matches the registry', 'On track')]),
]
TIERS = [
    ('Junior Accountant', '$1,600', '/mo', 'or $15 per hour', 'Bookkeeping, bank reconciliations and accounts payable for a single entity.', '', 'Get started', False),
    ('Accountant', '$2,500', '/mo', 'or $20 per hour', 'Monthly close, management reports and marketplace or Shopify accounting.', 'Popular', 'Get started', True),
    ('Senior Accountant', '$4,200', '/mo', 'or $25 per hour', 'Multi-entity close, KPI reporting, NetSuite and financial cleanup.', 'Advanced', 'Get started', False),
    ('Account Manager', 'Custom quote', '', 'Custom scope', 'A dedicated finance lead who runs a larger accounting team for you.', 'Enterprise', 'Talk to us', False),
]
# Same prices appear on the US and Canada country pages and fractional CFO pages.
CFO_TIERS = [
    ('CFO Advisory', '$3,500', '/mo', 'About 20 hours a month', 'A monthly review call, a cash forecast and a KPI pack, so you always know where you stand.', '', 'Get started', False),
    ('Fractional CFO', '$7,500', '/mo', 'About 40 hours a month', 'Budgets, board reporting and fundraising support from a CFO who also leads your finance team.', 'Full support', 'Get started', True),
    ('Financial Model Build', 'From $9,000', '', 'One-time project', 'A full financial model for a fundraise or a board plan, built around your business.', '', 'Get a quote', False),
]
FAQS = [
    ('How much do your accounting services cost?', 'For US and Canadian companies, monthly accounting plans start at $1,600. For Malaysia, Indonesia and the UAE, we send a fixed quote within one business day, based on your entity, transaction volume and the services you need.'),
    ('How much does a fractional CFO cost?', 'For US and Canadian companies, CFO Advisory is $3,500 a month for about 20 hours, and a full Fractional CFO is $7,500 a month for about 40 hours. A financial model build starts from $9,000 as a one-time project. All CFO prices are in US dollars. For Malaysia, Indonesia and the UAE, we send a fixed quote within one business day.'),
    ('Can you help a foreign company set up in Malaysia or Indonesia?', 'Yes. We register Sdn Bhd companies in Malaysia and PT PMA companies in Indonesia for foreign owners, and handle the bank account, tax registration, licences and work passes that follow.'),
    ('Can you take over from our current accountant?', 'Yes. We collect your records, catch up any backlog and take over the monthly close and filings, usually without you changing software.'),
    ('Which accounting software do you use?', 'We are an official Zoho partner and also work in Xero, QuickBooks and NetSuite. For e-commerce we connect Shopify and Amazon Seller Central.'),
    ('What does a fractional CFO do for my company?', 'A fractional CFO leads your finance part time: budgets, cash forecasts, fundraising and lender reporting, and board packs, without the cost of a full-time hire.'),
    ('How quickly can you start?', 'We reply within one business day. Most companies are set up with us and sending documents within the first week.'),
    ('Do I need to be based in the country?', 'No. Most of our clients run their business from another country. We work remotely and handle the local filings for you.'),
]
TAG = {'Fix first': 'kh-t-red', 'Fix next': 'kh-t-amber', 'Watch': 'kh-t-blue', 'On track': 'kh-t-green'}
CHECK = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" fill="none"><circle cx="10" cy="10" r="10" fill="#E0F2FE"/><path d="M6 10.5l2.5 2.5L14 7.5" stroke="#0369A1" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def ring(score):
    return '#16A34A' if score >= 75 else '#F59E0B' if score >= 60 else '#DC2626'

opts = '\n'.join('<button type="button" class="kh-opt" data-opt="%s" data-cta="%s" aria-pressed="%s"><span><strong>%s</strong><small>%s</small></span><i aria-hidden="true"></i></button>' % (k, e(c), 'true' if i == 0 else 'false', e(l), e(sub)) for i, (k, l, sub, c) in enumerate(OPTIONS))
promises = '\n'.join('<li>%s%s</li>' % (CHECK, e(p)) for p in PROMISES)
track = ''.join('<span>%s</span>' % e(t) for t in TOOLS * 2)
free = '\n'.join('''<a href="{href}" class="kh-tool ka-card"><span class="kh-tool-img"><img src="{img}" alt="" loading="lazy"><b>{country}</b></span><span class="kh-tool-body"><strong>{name}</strong><em>About 2 minutes, no email needed</em><span>{desc}</span><span class="kh-chips">{chips}</span><span class="kh-more">Try the {short}</span></span></a>'''.format(
    href=h, img=U.format(p, 640), country=e(c), name=e(n), desc=e(d), short=e(s), chips=''.join('<span>%s</span>' % e(x) for x in ch)) for c, n, s, d, ch, p, h in FREE_TOOLS)
pains = '\n'.join('<div class="kh-pain ka-card"><strong>%s</strong><p>%s</p></div>' % (e(a), e(b)) for a, b in PAINS)
tabs = '\n'.join('<button type="button" role="tab" class="kh-tab" data-path="%s" aria-selected="%s"><strong>%s</strong><small>%s</small></button>' % (k, 'true' if i == 0 else 'false', e(l), e(b)) for i, (k, l, b, *_r) in enumerate(PATHS))
panels = '\n'.join('''<div class="kh-panel" data-panel="{k}"{hidden}><div class="kh-panel-copy"><h3>{h}</h3><p>{body}</p><a href="#contact" class="btn filled">{cta}</a></div><div class="kh-svc-grid">{items}</div></div>'''.format(
    k=k, hidden='' if i == 0 else ' hidden', h=e(h), body=e(body), cta=e(cta), items=''.join('<a href="%s" class="kh-svc ka-card"><strong>%s</strong><span>%s</span></a>' % (u, e(n), e(d)) for n, d, u in items)) for i, (k, l, b, h, body, cta, items) in enumerate(PATHS))
countries = '\n'.join('<a href="%s" class="kh-country ka-card"><span class="kh-country-img"><img src="%s" alt="%s" loading="lazy"></span><span class="kh-country-body"><strong>%s</strong><span>%s</span><em>View %s services</em></span></a>' % (u, U.format(p, 640), e(alt), e(n), '<br>'.join(e(x) for x in lines.split('\n')), e(n)) for n, lines, p, alt, u in COUNTRIES)
steps = '\n'.join('<div class="kh-step ka-step"><em>Step %d</em><strong>%s</strong><p>%s</p></div>' % (i + 1, e(t), e(b)) for i, (t, b) in enumerate(STEPS))
area_tabs = '\n'.join('<button type="button" role="tab" class="kh-area" data-area="%d" aria-selected="%s">%s</button>' % (i, 'true' if i == 0 else 'false', e(a[0])) for i, a in enumerate(AREAS))
area_panels = '\n'.join('''<div class="kh-area-panel" data-area-panel="{i}"{hidden}><div class="kh-score"><span class="kh-ring" style="border-color:{ring}">{score}</span><div><strong>{label}</strong><p>{note}</p></div></div><ul class="kh-fixes">{fixes}</ul></div>'''.format(
    i=i, hidden='' if i == 0 else ' hidden', ring=ring(sc), score=sc, label=e(l), note=e(n), fixes=''.join('<li><span>%s</span><b class="%s">%s</b></li>' % (e(t), TAG[g], e(g)) for t, g in fx)) for i, (l, sc, n, fx) in enumerate(AREAS))
tier_html = lambda ts: '\n'.join('<div class="kh-tier ka-card%s"><div class="kh-tier-head"><strong>%s</strong>%s</div><p class="kh-price">%s<small>%s</small></p><p class="kh-hourly">%s</p><p class="kh-fit">%s</p><a href="#contact" class="btn%s">%s</a></div>' % (
    ' kh-tier-hl' if hl else '', e(n), '<b>%s</b>' % e(bd) if bd else '', e(p), e(per), e(hr), e(fit), ' filled' if hl else '', e(cta)) for n, p, per, hr, fit, bd, cta, hl in ts)
tiers, cfo_tiers = tier_html(TIERS), tier_html(CFO_TIERS)
faqs = '\n'.join('<details class="ka-faq"><summary>%s<span aria-hidden="true">+</span></summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQS)
faq_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQS]})
org_ld = json.dumps({'@context': 'https://schema.org', '@type': ['Organization', 'ProfessionalService'], 'name': 'Koral Advisory', 'url': 'https://www.koraladvisory.com/', 'logo': 'https://www.koraladvisory.com/images/logo-koral-advisory-transparent.png',
    'description': 'Accounting firm offering company setup, bookkeeping, tax, payroll and fractional CFO services in Malaysia, Indonesia, the UAE, the United States and Canada.',
    'contactPoint': {'@type': 'ContactPoint', 'telephone': '+60178769786', 'contactType': 'customer service'}, 'areaServed': ['Malaysia', 'Indonesia', 'United Arab Emirates', 'United States', 'Canada']})

TITLE = 'Accounting Firm in Malaysia, Indonesia and UAE | Koral Advisory'
DESC = 'Company setup, accounting, tax, payroll and fractional CFO services in Malaysia, Indonesia, the UAE, the US and Canada. Free plan and fixed quote in one business day.'
OG = U.format('1573164574572-cb89e39749b4', 1200)

HOME_CSS = '''<style>
.kh-wrap{max-width:1240px;margin:0 auto;padding:0 32px}
@media(max-width:640px){.kh-wrap{padding:0 20px}}
.kh h2{font-family:var(--font-display);font-size:clamp(28px,3.4vw,38px);line-height:1.15;letter-spacing:-0.02em;font-weight:800;color:#0F172A}
.kh .kh-lead{margin-top:12px;font-size:17px;line-height:1.6;color:#475569;max-width:680px}
.kh section{padding:88px 0}
.kh-bg{background:#F8FAFC}
.kh-hero{background:#F8FAFC;padding:64px 0 72px !important}
.kh-hero-grid{display:flex;gap:56px;align-items:flex-start}
.kh-hero-copy{flex:1 1 540px;min-width:0;padding-top:12px}
.kh-kicker{color:#0369A1;font-size:16px;font-weight:700;margin-bottom:18px}
.kh-hero h1{font-family:var(--font-display);font-size:clamp(36px,4.6vw,54px);line-height:1.08;letter-spacing:-0.03em;font-weight:800;color:#0F172A}
.kh-hero-sub{margin-top:22px;font-size:19px;line-height:1.6;color:#334155;max-width:560px}
.kh-promises{list-style:none;margin-top:26px;display:flex;flex-direction:column;gap:12px;font-size:16px}
.kh-promises li{display:flex;gap:10px;align-items:center}
.kh-hero-ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.kh-hero-grid{align-items:center}
.kh-film{position:relative;flex:0 1 520px;width:100%;min-width:0}
.kh-film-frame{position:relative;border-radius:24px;overflow:hidden;aspect-ratio:9/10;background:#F8FAFC}
.kh-film-frame::after{content:"";position:absolute;inset:0;border-radius:24px;box-shadow:inset 0 0 0 1px rgba(15,23,42,.08);pointer-events:none}
.kh-film video{display:block;width:100%;height:100%;object-fit:cover}
.kh-film-btns{position:absolute;right:14px;bottom:14px;display:flex;gap:8px;z-index:1}
.kh-film-btns button{display:flex;align-items:center;justify-content:center;gap:8px;height:44px;min-width:44px;padding:0 14px;border:1px solid rgba(15,23,42,.14);border-radius:100px;background:rgba(255,255,255,.94);color:#0F172A;font:inherit;font-size:13px;font-weight:700;cursor:pointer}
.kh-film-btns button[hidden]{display:none}
.kh-film-btns button:hover{background:#fff;border-color:#0369A1}
.kh-film-btns button:focus-visible{outline:3px solid #38BDF8;outline-offset:2px}
.kh-film-btns svg{width:16px;height:16px;flex-shrink:0}
.kh-quote{margin-top:48px;scroll-margin-top:100px}
.kh-quote .kh-opts{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
.kh-quote .kh-opt{align-items:flex-start}
.kh-quote-send{display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) auto;gap:12px;align-items:end}
.kh-quote .kh-submit{margin-top:0;min-height:46px;width:auto;min-width:236px;padding:0 24px;white-space:nowrap}
@media(max-width:1100px){.kh-quote .kh-opts{grid-template-columns:repeat(2,minmax(0,1fr))}.kh-quote-send{grid-template-columns:repeat(2,minmax(0,1fr))}.kh-quote .kh-submit{grid-column:1 / -1;width:100%;min-height:52px}}
@media(max-width:960px){.kh-hero-grid{gap:0;align-items:stretch}.kh-hero-copy{display:contents}.kh-film{flex:none;max-width:560px;margin-top:28px}.kh-hero-ctas,.kh-promises,.kh-badges{order:1}.kh-hero-ctas{order:0}.kh-quote{margin-top:32px}}
@media(max-width:560px){.kh-quote .kh-opts,.kh-quote-send{grid-template-columns:minmax(0,1fr)}.kh-film-btns{right:10px;bottom:10px}.kh-film-btns span{display:none}}
.kh-badges{display:flex;gap:10px;flex-wrap:wrap;margin-top:30px}
.kh-badges span{font-size:13px;font-weight:600;background:#fff;border:1px solid #E2E8F0;padding:8px 14px;border-radius:100px;color:#334155}
.kh-badges span:first-child{font-weight:700;color:#0F172A}
.kh-card{flex:1 1 470px;min-width:0;background:#fff;border-radius:20px;padding:28px;border:1px solid #E2E8F0;box-shadow:0 16px 32px rgba(15,23,42,.10)}
.kh-step-label{font-size:13px;font-weight:700;color:#0369A1}
.kh-card-q{margin:4px 0 14px;font-size:20px;font-weight:700}
.kh-opts{display:flex;flex-direction:column;gap:8px}
.kh-opt{text-align:left;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:12px;padding:11px 14px;min-height:52px;border-radius:12px;border:1.5px solid #E2E8F0;background:#fff;color:#0F172A;font:inherit;transition:border-color .2s ease,background .2s ease}
.kh-opt:hover{border-color:#0369A1}
.kh-opt span{display:flex;flex-direction:column;gap:1px}.kh-opt strong{font-size:15px}.kh-opt small{font-size:13px;color:#475569}
.kh-opt i{width:18px;height:18px;border-radius:50%;border:2px solid #CBD5E1;flex-shrink:0;transition:background .2s ease,border-color .2s ease}
.kh-opt[aria-pressed="true"]{border-color:#0369A1;background:#F0F9FF}.kh-opt[aria-pressed="true"] i{border-color:#0369A1;background:#0369A1;box-shadow:inset 0 0 0 3px #fff}
.kh-grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.kh-form label{display:block;font-size:13px;font-weight:600;color:#334155}
.kh-form input,.kh-form select,.kh-form textarea{display:block;margin-top:6px;width:100%;min-height:46px;border:1px solid #CBD5E1;border-radius:10px;padding:10px 14px;font:inherit;font-size:15px;color:#0F172A;background:#fff}
.kh-form .kh-submit{width:100%;margin-top:16px;min-height:52px;border:0;border-radius:100px;background:#0369A1;color:#fff;font:inherit;font-size:16px;font-weight:700;cursor:pointer}
.kh-form .kh-submit:hover{background:#075985}
.kh-note{margin-top:10px;font-size:13px;color:#475569;text-align:center}
.ka-form-status{display:block;margin-top:10px;font-size:14px;text-align:center}.ka-form-status.ok{color:#15803D}.ka-form-status.err{color:#B91C1C}
.kh-strip{background:#fff;border-bottom:1px solid #E2E8F0;padding:26px 0 !important}
.kh-strip .kh-wrap{display:flex;align-items:center;gap:32px}
.kh-strip-label{font-size:14px;color:#475569;font-weight:600;flex-shrink:0}
.kh-marquee{overflow:hidden;flex:1;min-width:0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.kh-track{display:flex;gap:56px;width:max-content;animation:khSlide 36s linear infinite}
.kh-track span{font-size:18px;font-weight:800;color:#334155;white-space:nowrap}
@keyframes khSlide{to{transform:translateX(-50%)}}
.kh-g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:32px}
.kh-g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:36px}
.kh-g5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;margin-top:36px}
.ka-card{transition:transform .25s ease,box-shadow .25s ease}
.ka-card:hover{transform:translateY(-4px);box-shadow:0 14px 28px rgba(15,23,42,.10)}
.kh-tool{color:#0F172A;border:1px solid #E2E8F0;border-radius:18px;background:#fff;display:flex;flex-direction:column;overflow:hidden}
.kh-tool-img{display:block;height:130px;overflow:hidden;position:relative}
.kh-tool-img img,.kh-country-img img{transition:transform .6s ease}
.ka-card:hover .kh-tool-img img,.ka-card:hover .kh-country-img img{transform:scale(1.05)}
.kh-tool-img b{position:absolute;left:16px;top:16px;background:#fff;color:#0F172A;font-size:12px;font-weight:700;padding:5px 12px;border-radius:100px}
.kh-tool-body{display:flex;flex-direction:column;gap:10px;padding:22px;flex:1}
.kh-tool-body strong{font-size:20px;font-weight:800}
.kh-tool-body em{font-style:normal;font-size:13px;font-weight:600;color:#0369A1}
.kh-tool-body > span{font-size:15px;line-height:1.6;color:#334155}
.kh-chips{display:flex !important;gap:6px;flex-wrap:wrap}.kh-chips span{font-size:12px;font-weight:600;background:#F1F5F9;color:#334155;padding:5px 10px;border-radius:100px}
.kh-more{margin-top:auto;padding-top:8px;font-weight:700;color:#0369A1 !important}
.kh-ready{margin-top:20px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;background:#F0F9FF;border:1px solid #BAE6FD;border-radius:16px;padding:20px 24px;font-size:16px}
.kh-split{display:flex;gap:56px;align-items:stretch}
.kh-photo{flex:1 1 480px;min-width:0;border-radius:20px;overflow:hidden;min-height:420px;position:relative}
.kh-photo img{position:absolute;inset:0}
.kh-split-copy{flex:1 1 560px;min-width:0}
.kh-pains{display:flex;flex-direction:column;gap:14px;margin-top:28px}
.kh-pain{border:1px solid #E2E8F0;border-radius:16px;padding:20px 22px;background:#fff}
.kh-pain strong{font-size:18px}.kh-pain p{margin-top:8px;font-size:16px;line-height:1.6;color:#334155}
.kh-tabs{display:flex;gap:12px;margin-top:32px;flex-wrap:wrap}
.kh-tab{cursor:pointer;text-align:left;padding:14px 22px;min-height:60px;border-radius:14px;border:1.5px solid #CBD5E1;background:#fff;color:#0F172A;display:flex;flex-direction:column;gap:2px;font:inherit}
.kh-tab strong{font-size:17px}.kh-tab small{font-size:14px;color:#475569}
.kh-tab[aria-selected="true"]{background:#0F172A;border-color:#0F172A;color:#fff}.kh-tab[aria-selected="true"] small{color:#CBD5E1}
.kh-panel{display:flex;gap:48px;margin-top:36px;align-items:flex-start}
.kh-panel[hidden]{display:none}
.kh-panel-copy{flex:1 1 360px;min-width:0}
.kh-panel-copy h3{font-size:26px;font-weight:800;letter-spacing:-0.01em}
.kh-panel-copy p{margin:14px 0 24px;font-size:17px;line-height:1.65;color:#334155}
.kh-svc-grid{flex:1 1 580px;min-width:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.kh-svc{color:#0F172A;border:1px solid #E2E8F0;border-radius:14px;padding:18px 20px;background:#fff;display:block}
.kh-svc strong{display:block;font-size:16px}.kh-svc span{display:block;margin-top:6px;font-size:14px;line-height:1.55;color:#475569}
.kh-country{color:#0F172A;background:#F8FAFC;border-radius:16px;border:1px solid #E2E8F0;display:flex;flex-direction:column;overflow:hidden}
.kh-country-img{display:block;aspect-ratio:3/2;overflow:hidden}
.kh-country-body{display:flex;flex-direction:column;gap:12px;padding:20px;flex:1}
.kh-country-body strong{font-size:19px;font-weight:800}.kh-country-body span{font-size:14px;line-height:1.7;color:#475569}.kh-country-body em{font-style:normal;font-size:14px;font-weight:700;color:#0369A1;margin-top:auto}
.kh-step{border-top:3px solid #0369A1;padding-top:18px}
.kh-step em{font-style:normal;font-size:15px;font-weight:700;color:#0369A1}.kh-step strong{display:block;margin-top:8px;font-size:19px;font-weight:800}.kh-step p{margin-top:10px;font-size:15px;line-height:1.6;color:#475569}
.kh-report{flex:1 1 600px;min-width:0;background:#fff;border:1px solid #E2E8F0;border-radius:20px;padding:26px;box-shadow:0 16px 32px rgba(15,23,42,.08)}
.kh-report-head{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:13px;color:#475569}.kh-report-head strong{font-size:17px;color:#0F172A}
.kh-areas{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
.kh-area{cursor:pointer;min-height:44px;padding:10px 14px;border-radius:100px;font:inherit;font-size:14px;font-weight:600;border:1px solid #CBD5E1;background:#fff;color:#334155}
.kh-area[aria-selected="true"]{background:#0369A1;border-color:#0369A1;color:#fff}
.kh-area-panel[hidden]{display:none}
.kh-score{margin-top:22px;display:flex;gap:24px;align-items:center;flex-wrap:wrap}
.kh-ring{width:108px;height:108px;border-radius:50%;border:8px solid;display:flex;align-items:center;justify-content:center;flex-shrink:0;font-size:32px;font-weight:800}
.kh-score strong{font-size:19px}.kh-score p{margin-top:6px;font-size:15px;line-height:1.55;color:#334155}
.kh-fixes{list-style:none;margin-top:20px;display:flex;flex-direction:column;gap:10px}
.kh-fixes li{display:flex;justify-content:space-between;gap:16px;background:#F1F5F9;border-radius:10px;padding:12px 14px;font-size:14px}
.kh-t-red{color:#B91C1C}.kh-t-amber{color:#B45309}.kh-t-blue{color:#0369A1}.kh-t-green{color:#15803D}
.kh-tier{background:#fff;border-radius:18px;padding:24px;border:1px solid #E2E8F0;display:flex;flex-direction:column;gap:10px}
.kh-price-sub{margin-top:56px;font-family:var(--font-display);font-size:26px;line-height:1.2;letter-spacing:-0.02em;font-weight:800;color:#0F172A}
.kh-tier-hl{border:2px solid #0369A1}
.kh-tier-head{display:flex;justify-content:space-between;align-items:center;gap:8px;min-height:26px}.kh-tier-head strong{font-size:17px}
.kh-tier-head b{font-size:12px;background:#0369A1;color:#fff;padding:4px 10px;border-radius:100px}
.kh-price{font-size:32px;font-weight:800;letter-spacing:-0.02em}.kh-price small{font-size:15px;color:#475569;font-weight:600}
.kh-hourly{font-size:14px;color:#475569}.kh-fit{font-size:14px;line-height:1.6;color:#334155;flex:1}
.kh-tier .btn{justify-content:center;margin-top:8px}
.kh-stories{display:flex;gap:20px;margin-top:32px}
.kh-story{flex:1 1 0;min-width:0;border:2px dashed #CBD5E1;border-radius:18px;padding:26px;background:#F8FAFC;font-size:17px;line-height:1.65;color:#334155}
.kh-faqs{max-width:880px;margin:0 auto}
.kh-faqs details{background:#fff;border:1px solid #E2E8F0;border-radius:14px;padding:0 22px;margin-top:12px}
.kh-faqs summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:16px;min-height:60px;font-size:17px;font-weight:700}
.kh-faqs summary::-webkit-details-marker{display:none}
.kh-faqs summary span{font-size:24px;color:#0369A1;font-weight:500;transition:transform .2s ease}
.kh-faqs details[open] summary span{transform:rotate(45deg)}
.kh-faqs details p{padding-bottom:20px;font-size:16px;line-height:1.65;color:#334155}
.kh-contact{display:flex;gap:56px;align-items:flex-start}
.kh-contact-copy{flex:1 1 420px;min-width:0}
.kh-contact-copy p{margin-top:16px;font-size:17px;line-height:1.65;color:#334155}
.kh-contact-copy a{color:#0369A1}
.kh-wa{display:inline-block;margin-top:24px;background:#25D366;color:#0F172A !important;font-weight:700;padding:14px 22px;border-radius:100px}
.kh-contact-photo{margin-top:32px;border-radius:18px;overflow:hidden;aspect-ratio:3/2}
.kh-contact-card{flex:1 1 560px;min-width:0;background:#F8FAFC;border:1px solid #E2E8F0;border-radius:20px;padding:28px}
.kh-contact-card .kh-full{grid-column:1 / -1}
@keyframes khRise{from{opacity:0;transform:translateY(18px)}}
.kh-r1{animation:khRise .7s ease-out both}.kh-r2{animation:khRise .7s ease-out .12s both}.kh-r3{animation:khRise .7s ease-out .24s both}.kh-r4{animation:khRise .8s ease-out .3s both}
@media(max-width:960px){.kh-hero-grid,.kh-split,.kh-panel,.kh-contact,.kh-stories{flex-direction:column}.kh-g3,.kh-g4{grid-template-columns:repeat(1,minmax(0,1fr))}.kh-g5{grid-template-columns:repeat(2,minmax(0,1fr))}.kh-strip .kh-wrap{flex-direction:column;align-items:flex-start}.kh-photo{min-height:260px}}
@media(max-width:560px){.kh-g5,.kh-svc-grid,.kh-grid2{grid-template-columns:repeat(1,minmax(0,1fr))}}
@media(prefers-reduced-motion:reduce){.kh-track,.kh-r1,.kh-r2,.kh-r3,.kh-r4{animation:none}.ka-card,.kh-tool-img img,.kh-country-img img{transition:none}.ka-card:hover,.ka-card:hover img{transform:none}}
</style>'''

HOME_JS = '''<script>
(function(){
  var opts=document.querySelectorAll('.kh-opt'), cta=document.getElementById('kh-hero-cta'), need=document.getElementById('kh-need');
  opts.forEach(function(b){ b.addEventListener('click', function(){ opts.forEach(function(x){ x.setAttribute('aria-pressed', x===b ? 'true' : 'false'); }); cta.textContent=b.getAttribute('data-cta'); need.value=b.querySelector('strong').textContent; }); });
  function tabs(sel, attr, panelAttr){ var t=document.querySelectorAll(sel); t.forEach(function(b){ b.addEventListener('click', function(){ t.forEach(function(x){ x.setAttribute('aria-selected', x===b ? 'true' : 'false'); }); document.querySelectorAll('['+panelAttr+']').forEach(function(p){ p.hidden = p.getAttribute(panelAttr)!==b.getAttribute(attr); }); }); }); }
  tabs('.kh-tab','data-path','data-panel'); tabs('.kh-area','data-area','data-area-panel');
  var mq=window.matchMedia('(prefers-reduced-motion: reduce)'), track=document.querySelector('.kh-track');
  function motion(){ if(track) track.style.animationPlayState = mq.matches ? 'paused' : 'running'; }
  // Hero film: plays once without sound, then rests on the logo. Does not start by itself for reduced motion or data saver.
  (function(){
    var v=document.querySelector('#kh-film video'); if(!v) return;
    var play=document.getElementById('kh-film-play'), snd=document.getElementById('kh-film-sound'), touched=false;
    var I=function(d){ return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+d+'</svg>'; };
    var P=I('<path d="M7 4l13 8-13 8z" fill="currentColor"/>'), S=I('<path d="M8 5v14M16 5v14"/>'), R=I('<path d="M4 12a8 8 0 1 0 2.5-5.8M4 4v5h5"/>');
    var ON=I('<path d="M4 9v6h4l5 4V5L8 9zM17 9a4 4 0 0 1 0 6M19.5 6.5a8 8 0 0 1 0 11"/>'), OFF=I('<path d="M4 9v6h4l5 4V5L8 9zM17 9.5l5 5M22 9.5l-5 5"/>');
    function ui(){
      var run=!v.paused && !v.ended;
      play.innerHTML = run ? S : (v.ended ? R+'<span>Replay</span>' : P+'Play film');
      play.setAttribute('aria-label', run ? 'Pause film' : (v.ended ? 'Replay film' : 'Play film'));
      snd.innerHTML = v.muted ? OFF : ON; snd.hidden = !run;
      snd.setAttribute('aria-label', v.muted ? 'Turn sound on' : 'Turn sound off');
    }
    function go(){ var p=v.play(); if(p && p.catch) p.catch(function(){ if(v.currentTime===0) v.poster=v.getAttribute('data-end'); ui(); }); }
    play.addEventListener('click', function(){ touched=true; if(v.paused || v.ended) go(); else v.pause(); });
    snd.addEventListener('click', function(){ v.muted=!v.muted; });
    ['play','pause','ended','volumechange'].forEach(function(n){ v.addEventListener(n, ui); });
    var saver=navigator.connection && navigator.connection.saveData, still=mq.matches || saver;
    if(still) v.poster=v.getAttribute('data-end');
    if('IntersectionObserver' in window) new IntersectionObserver(function(es){ es.forEach(function(x){
      if(!x.isIntersecting) v.pause();
      else if(!still && !touched && !v.ended) go();
    }); },{threshold:.35}).observe(v);
    else if(!still) go();
    ui();
  })();
  motion(); if(mq.addEventListener) mq.addEventListener('change', motion);
})();
</script>'''

W3F = '<input type="hidden" name="access_key" value="fadf68e3-fb60-47f9-8ebd-bc38d1a28099">'
country_opts = ''.join('<option value="%s">%s</option>' % (c, c) for c in ['Malaysia', 'Indonesia', 'UAE', 'United States', 'Canada', 'Not sure yet'])

BODY = f'''<main class="kh">
<section class="kh-hero">
<div class="kh-wrap kh-hero-grid">
<div class="kh-hero-copy">
<p class="kh-kicker kh-r1">Accounting firm for Malaysia, Indonesia, the UAE, the US and Canada</p>
<h1 class="kh-r1">Company setup, accounting, tax and fractional CFO services, handled by one team.</h1>
<p class="kh-hero-sub kh-r2">Tell us what you need. Within one business day you get a clear plan and a fixed quote, so you know exactly what it will take and what it will cost.</p>
<ul class="kh-promises kh-r3">
{promises}
</ul>
<div class="kh-hero-ctas kh-r3"><a href="#quote" class="btn filled">Get my free plan</a><a href="https://wa.me/60178769786" class="btn" target="_blank" rel="noopener">WhatsApp us</a></div>
<div class="kh-badges kh-r3"><span>Official Zoho partner</span><span>Works in Xero, QuickBooks and NetSuite</span><span>Led by qualified accountants with Big Four experience</span></div>
</div>
<div class="kh-film kh-r4" id="kh-film">
<div class="kh-film-frame"><video muted playsinline preload="metadata" poster="images/hero/koral-film-start.jpg" data-end="images/hero/koral-film-end.jpg" width="900" height="1000" aria-label="Short film: scattered invoices and amounts fall into line, grow into a chart and become the Koral Advisory logo, with the words Every number, in line."><source src="images/hero/koral-film.mp4" type="video/mp4"></video></div>
<div class="kh-film-btns"><button type="button" id="kh-film-sound"></button><button type="button" id="kh-film-play"></button></div>
</div>
</div>
<div class="kh-wrap">
<form id="quote" class="kh-card kh-form kh-quote kh-r4" action="https://api.web3forms.com/submit" method="POST" data-ka-form="hero">
{W3F}
<input type="hidden" name="subject" value="New quote request from the Koral Advisory homepage">
<input type="hidden" name="need" id="kh-need" value="Set up a company">
<p class="kh-step-label">Step 1 of 2</p>
<p class="kh-card-q">What do you need help with?</p>
<div class="kh-opts">
{opts}
</div>
<p class="kh-step-label" style="margin-top:22px">Step 2 of 2</p>
<p class="kh-card-q">Where should we send your plan?</p>
<div class="kh-quote-send">
<label>Full name<input type="text" name="name" autocomplete="name" required></label>
<label>Work email<input type="email" name="email" autocomplete="email" required></label>
<label>WhatsApp number<input type="tel" name="whatsapp" autocomplete="tel" placeholder="+60"></label>
<label>Country<select name="country">{country_opts}</select></label>
<button type="submit" class="kh-submit" id="kh-hero-cta">Get my setup plan</button>
</div>
<p class="kh-note">Free, with no obligation. We reply within one business day.</p>
<span class="ka-form-status" role="status"></span>
</form>
</div>
</section>

<section class="kh-strip" aria-label="Software we work in">
<div class="kh-wrap"><span class="kh-strip-label">We work in the software you already use</span><div class="kh-marquee"><div class="kh-track">{track}</div></div></div>
</section>

<section id="tools" style="padding-bottom:40px">
<div class="kh-wrap">
<h2>Free tools. No email needed.</h2>
<p class="kh-lead">Answer a few quick questions and get an honest answer, with the source and date behind every rule we used.</p>
<div class="kh-g3">
{free}
</div>
<div class="kh-ready"><p><strong>Not sure where to start?</strong> The free Finance Readiness Check gives a broader read on where your finance function stands.</p><a href="koral-advisory-readiness-check.html" class="btn filled">Try the Readiness Check</a></div>
</div>
</section>

<section style="padding-top:48px">
<div class="kh-wrap kh-split">
<div class="kh-photo"><img src="{U.format('1573164574572-cb89e39749b4', 1200)}" alt="Accounting team meeting around a conference table" loading="lazy"></div>
<div class="kh-split-copy">
<h2>Most companies come to us with one of these problems</h2>
<div class="kh-pains">
{pains}
</div>
</div>
</div>
</section>

<section id="services" class="kh-bg">
<div class="kh-wrap">
<h2>Accounting, tax, payroll and corporate services</h2>
<p class="kh-lead">Pick what you need now. Add more as you grow, with the same team.</p>
<div class="kh-tabs" role="tablist" aria-label="Service groups">
{tabs}
</div>
{panels}
</div>
</section>

<section id="countries">
<div class="kh-wrap">
<h2>Company setup and accounting in five countries</h2>
<p class="kh-lead">Start in one country and add the next when you are ready. Your books, filings and reports stay with one team.</p>
<div class="kh-g5">
{countries}
</div>
</div>
</section>

<section class="kh-bg">
<div class="kh-wrap">
<h2>How it works</h2>
<div class="kh-g4">
{steps}
</div>
</div>
</section>

<section id="readiness">
<div class="kh-wrap kh-split" style="align-items:center">
<div class="kh-split-copy" style="flex:1 1 400px">
<h2>Free Finance Readiness Check</h2>
<p class="kh-lead">Answer a few questions about your company. You get a score in six areas, a ranked list of what to fix first and the package that fits. Your answers are saved as you go.</p>
<a href="koral-advisory-readiness-check.html" class="btn filled" style="margin-top:26px">Start my Readiness Check</a>
</div>
<div class="kh-report">
<div class="kh-report-head"><strong>Sample report</strong><span>Example company, Malaysia</span></div>
<div class="kh-areas" role="tablist" aria-label="Report areas">
{area_tabs}
</div>
{area_panels}
</div>
</div>
</section>

<section id="pricing" class="kh-bg">
<div class="kh-wrap">
<h2>Clear monthly pricing</h2>
<p class="kh-lead">Outsourced accounting for US and Canadian companies, billed monthly or hourly. For Malaysia, Indonesia and the UAE we send a fixed quote within one business day, based on your entity and volume.</p>
<div class="kh-g4">
{tiers}
</div>
<h3 class="kh-price-sub" id="cfo-pricing">Fractional CFO</h3>
<p class="kh-lead">Senior finance leadership for US and Canadian companies, without a full-time hire. Prices in US dollars.</p>
<div class="kh-g3">
{cfo_tiers}
</div>
</div>
</section>

<section id="faq" class="kh-bg">
<div class="kh-wrap kh-faqs">
<h2>Frequently asked questions</h2>
{faqs}
</div>
</section>

<section id="contact">
<div class="kh-wrap kh-contact">
<div class="kh-contact-copy">
<h2>Get a free plan and a fixed quote</h2>
<p>Tell us about your company and what you need. We reply within one business day with what to do first and what it will cost.</p>
<p><strong>Prefer to chat?</strong> <a href="https://wa.me/60178769786">WhatsApp +60 17 876 9786</a><br><strong>Email</strong> <a href="mailto:alisyed@koralbyte.com">alisyed@koralbyte.com</a></p>
<a href="https://wa.me/60178769786" class="kh-wa">Message us on WhatsApp</a>
<div class="kh-contact-photo"><img src="{U.format('1542744173-8e7e53415bb0', 1000)}" alt="Finance team reviewing a presentation with a client" loading="lazy"></div>
</div>
<form class="kh-contact-card kh-form contact-form" id="contact-form" action="https://api.web3forms.com/submit" method="POST">
{W3F}
<input type="hidden" name="subject" value="New Contact from Koral Advisory">
<div class="kh-grid2">
<label>Full name<input type="text" name="name" autocomplete="name" required></label>
<label>Work email<input type="email" name="email" autocomplete="email" required></label>
<label>WhatsApp number<input type="tel" name="whatsapp" autocomplete="tel"></label>
<label>Company<input type="text" name="company" autocomplete="organization"></label>
<label>Country<select name="country" id="contact-country" required><option value="">Select country</option>{country_opts}</select></label>
<label>Service needed<select name="services" id="contact-services"><option value="">Select a country first</option></select></label>
<label class="kh-full">What do you need help with?<textarea name="message" rows="4"></textarea></label>
</div>
<button type="submit" class="kh-submit">Send my request</button>
<p class="kh-note">We use your details only to reply to this request.</p>
<p class="form-status" id="contact-form-status" role="status"></p>
</form>
</div>
</section>
</main>'''

HEAD = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="images/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="images/favicon-180.png">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<link rel="canonical" href="https://www.koraladvisory.com/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Koral Advisory">
<meta property="og:title" content="{e(TITLE)}">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:url" content="https://www.koraladvisory.com/">
<meta property="og:image" content="{OG}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(TITLE)}">
<meta name="twitter:description" content="{e(DESC)}">
<meta name="twitter:image" content="{OG}">
<script type="application/ld+json">{org_ld}</script>
<script type="application/ld+json">{faq_ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="{U.format('1573164574572-cb89e39749b4', 1200)}">
{base_css}
<link rel="stylesheet" href="css/koral-site.css">
{HOME_CSS}
</head>
<body>
'''

hdr = header.replace('href="#contact" class="btn filled">Get a free quote', 'href="#contact" class="btn filled">Get a free quote')
out = HEAD + hdr + '\n' + BODY + '\n' + footer + '\n' + wa_float + '\n' + page_js + '\n' + HOME_JS + '\n<script src="js/koral-site.js" defer></script>\n</body>\n</html>\n'
open('koral-advisory-home.html', 'w', encoding='utf-8').write(out)
print('wrote koral-advisory-home.html', len(out))
