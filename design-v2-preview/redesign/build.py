"""Build the redesign prototypes (static HTML, synthetic Beta numbers only).

    python3 build.py      -> director.html pln-head.html employee.html school.html data-quality.html index.html

Every page ends with a «ما حُفظ من V1» map: each element of the V1 screen and where it lives now. Nothing of V1 is
dropped; anything moved is listed, so the direction can be approved against the preservation rule.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
NAV = json.loads((HERE / "data" / "nav_roles.json").read_text(encoding="utf-8"))   # real Beta menus per role

I = {  # inline icons (stroke, 24 grid)
    "home": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>',
    "inbox": '<path d="M4 13l3-8h10l3 8"/><path d="M4 13v6h16v-6h-5l-1 2h-4l-1-2z"/>',
    "school": '<path d="M3 10l9-5 9 5-9 5z"/><path d="M7 12v5c3 2 7 2 10 0v-5"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.5 3.4-5.5 6.5-5.5s5.7 2 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 010 7M18 14.8c2 .8 3.2 2.6 3.6 5.2"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M21 20H3"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "file": '<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>',
    "upload": '<path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v4h16v-4"/>',
    "download": '<path d="M12 4v12M7 11l5 5 5-5"/><path d="M4 20h16"/>',
    "print": '<path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    "bell": '<path d="M6 16V11a6 6 0 0112 0v5l2 2H4z"/><path d="M10 20a2 2 0 004 0"/>',
    "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    "alert": '<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17v.5"/>',
    "check": '<path d="M5 12l5 5 9-10"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3 2"/>',
    "edit": '<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13 7l4 4"/>',
    "swap": '<path d="M4 8h14l-3-3M20 16H6l3 3"/>',
    "more": '<circle cx="5" cy="12" r="1.3"/><circle cx="12" cy="12" r="1.3"/><circle cx="19" cy="12" r="1.3"/>',
    "filter": '<path d="M4 5h16l-6 8v6l-4-2v-4z"/>',
    "build": '<path d="M4 21V8l8-5 8 5v13"/><path d="M9 21v-6h6v6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "trash": '<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "map": '<path d="M9 4l-6 2v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
    "book": '<path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2z"/><path d="M4 19V5"/>',
    "arrow": '<path d="M15 6l-6 6 6 6"/>',
}


def ic(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'


def rail(role, items, current, nfuncs=0):
    lis = []
    for section, entries in items:
        lis.append(f'<div><div class="ws-title">{section}</div><ul class="nav">')
        for label, icon, count, hot in entries:
            cur = ' aria-current="page"' if label == current else ""
            c = f'<span class="count{" hot" if hot else ""}">{count}</span>' if count else ""
            lis.append(f'<li><a href="#"{cur}>{ic(icon)}<span>{label}</span>{c}</a></li>')
        lis.append("</ul></div>")
    return f"""<aside class="rail" aria-label="مساحات العمل">
 <div class="brand"><div class="mark">ع</div><div><b>نظام المعلومات الإداري</b><span>مديرية التربية والتعليم — العقبة</span></div></div>
 {''.join(lis)}
 <a class="rail-all" href="#" data-all-funcs>{ic('grid','i s')}كل وظائفي ({nfuncs}) — لا شيء مخفي</a>
 <div class="foot">{role}<br>العام الدراسي 2026/2027 (النشط)</div>
</aside>"""


def top(initial, name, role, ai_ctx):
    return f"""<header class="top">
 <div class="search" role="search">{ic('search')}<span>ابحث عن مدرسة، موظف، رقم وزاري، أو إجراء…</span><kbd>Ctrl K</kbd></div>
 <span class="sp"></span><span class="chip-env">نسخة تجريبية · بيانات غير حقيقية</span>
 <a class="btn-ai" href="#ai">{ic('spark','i s')}اسأل عن {ai_ctx}</a>
 <a class="iconbtn" href="#" aria-label="التنبيهات">{ic('bell')}<span class="dot"></span></a>
 <div class="me"><div class="avatar">{initial}</div><div class="who"><div>{name}</div><div class="xs muted">{role}</div></div></div>
</header>"""


PRESERVED = []


def page(fname, title, role_rail, rail_items, current, initial, name, role, ai_ctx, body, preserved,
         nav="demo_dir", answers=(), records=()):
    funcs = NAV[nav]
    rd = json.dumps({"funcs": funcs, "answers": list(answers), "records": list(records) + RECORDS}, ensure_ascii=False)
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in preserved)
    PRESERVED.append((title, list(preserved)))
    html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — نموذج إعادة التصميم</title><link rel="stylesheet" href="rd.css"></head>
<body><div class="app">
{rail(role_rail, rail_items, current, len(funcs))}
<div class="main">
{top(initial, name, role, ai_ctx)}
<main class="page" id="main">
{body}
<section class="card" aria-labelledby="pv"><div class="hd"><h2 id="pv">ما حُفظ من V1 في هذه الصفحة</h2><span class="v1">التطوير وليس الاستبدال</span></div>
<table class="tbl"><thead><tr><th>العنصر في V1</th><th>مكانه في التصميم الجديد</th><th>الحالة</th></tr></thead><tbody>{rows}</tbody></table>
<div class="ft muted">نموذج للاعتماد البصري. المؤشرات من بيانات النسخة التجريبية؛ عناصر الطوابير التي لا مقابل لها في البيانات التجريبية توضيحية. لا يغير قاعدة عمل ولا صلاحية ولا معادلة.</div></section>
</main></div></div>
<script>window.RD={rd};</script><script src="rd.js" defer></script></body></html>
"""
    (HERE / fname).write_text(html, encoding="utf-8")


SCHOOLS = ["مدرسة الأفق الخاصة", "مدرسة الخليج الثانوية الشاملة للبنات", "مدرسة الرمال الأساسية للبنين",
           "مدرسة الشروق الأساسية المختلطة", "مدرسة الشعاب المرجانية الأساسية للبنات", "مدرسة الصخور الحمراء الثانوية للبنين",
           "مدرسة القمر الأساسية المختلطة", "مدرسة الميناء الثانوية للبنين", "مدرسة النخيل الأساسية للبنين",
           "مدرسة الواحة الأساسية للبنات", "مدرسة وادي عربة الأساسية المختلطة", "مدرسة البحر الأحمر الأساسية للبنين"]
RECORDS = ([{"g": "المدارس", "t": n + " (تجريبية)", "s": "ملف مدرسة", "href": "school.html", "k": "مدرسه"} for n in SCHOOLS] +
           [{"g": "الموظفون", "t": f"موظف تجريبي 04 01 0{i}", "s": "ملف موظف", "href": "employee.html", "k": f"SHARED-DEMO-04-01-0{i}"}
            for i in range(1, 6)])


# ------------------------------------------------------------------ shared rails
DIR_RAIL = [
    ("مكتبي", [("يحتاج قراري", "inbox", "6", True), ("لوحة الإدارة العليا", "grid", "", False),
               ("المراسلات", "mail", "3", False)]),
    ("المديرية", [("المدارس", "school", "", False), ("الموظفون", "users", "", False),
                  ("الأقسام", "build", "", False), ("التقارير والإحصاءات", "chart", "", False),
                  ("جودة البيانات", "shield", "", False)]),
    ("المعرفة", [("الأدلة والإجراءات", "book", "", False)]),
]
PLN_RAIL = [
    ("مكتبي", [("مكتب القسم", "inbox", "7", True), ("المراسلات", "mail", "2", False)]),
    ("التخطيط", [("دليل المدارس", "school", "", False), ("التشكيلات والبطاقات", "file", "", False),
                 ("توزيع التاسع", "swap", "", False), ("الإحصائيات", "chart", "", False),
                 ("الموقف الفني", "grid", "", False), ("المدارس الجديدة والإضافات", "plus", "", False)]),
    ("الجودة والمعرفة", [("جودة بيانات القسم", "shield", "22", False), ("أدلة القسم", "book", "", False)]),
]
HR_RAIL = [
    ("مكتبي", [("مكتب القسم", "inbox", "5", True)]),
    ("شؤون الموظفين", [("سجل الموظفين", "users", "", False), ("الملاكات", "grid", "", False),
                       ("النقل والتكليف", "swap", "", False), ("الحركات الوظيفية", "clock", "", False),
                       ("الإضافي والعقود", "file", "", False), ("بطاقات التشكيلات", "file", "", False)]),
    ("الجودة والمعرفة", [("تحتاج انتباهًا", "shield", "", False), ("أدلة القسم", "book", "", False)]),
]


def kpi(label, value, unit="", note="", trend=None, alert=False, bar=None):
    t = f'<span class="trend {trend[0]}">{trend[1]}</span>' if trend else ""
    b = f'<div class="bar" aria-hidden="true"><i style="width:{bar[0]}%" class="{bar[1]}"></i></div>' if bar else ""
    return (f'<div class="card kpi{" alert" if alert else ""}"><div class="l">{label}</div>'
            f'<div class="v num">{value} <small>{unit}</small></div><div class="d muted">{t}{note}</div>{b}</div>')


def todo(icon, tone, title, meta, action, detail="", verb="", q=""):
    attrs = (f' data-detail="{detail}"' if detail else "") + (f' data-verb="{verb}"' if verb else "") + (f' data-q="{q}"' if q else "")
    return (f'<li{attrs}><div class="ic {tone}">{ic(icon)}</div><div><b>{title}</b><div class="meta">{meta}</div></div>'
            f'<a class="btn sm" href="#">{action}</a></li>')


def ai(ctx, questions, source):
    qs = "".join(f'<a class="q" href="#">{q}</a>' for q in questions)
    return (f'<section class="ai" id="ai" aria-labelledby="ai-h"><h2 id="ai-h">{ic("spark")}المساعد</h2>'
            f'<div class="ctx">يعرف أنك في: {ctx} — ويجيب ضمن صلاحياتك فقط</div>{qs}'
            f'<div class="box">{ic("search","i s")}اكتب سؤالك عن هذه الصفحة…</div><div class="src">{source}</div></section>')


# ------------------------------------------------------------------ 1. director
# district, schools, male, female, mixed, students, vocational, sections, pupils/section, required, actual, deficit,
# surplus, pupils/teacher, admins allotted, admins available, rooms, labs (Beta director table, 2026-12-05; students
# from the planning statistics)
DIST = [("لواء قصبة العقبة", 4, 2, 2, 0, 573, 0, 39, "20.8", 48, 48, 8, 8, "—", 0, 0, 0, 0, ""),
        ("قضاء وادي عربة", 2, 1, 0, 1, 415, 0, 19, "21.8", 24, 24, 4, 4, "—", 0, 0, 0, 0, ""),
        ("تجميع: قصبة العقبة + وادي عربة", 6, 3, 2, 1, 988, 0, 58, "21.1", 72, 72, 12, 12, "—", 0, 0, 0, 0, "agg"),
        ("لواء القويرة", 2, 1, 0, 1, 291, 0, 23, "20", 24, 24, 4, 4, "—", 0, 0, 0, 0, ""),
        ("قضاء الديسة", 2, 0, 1, 1, 440, 0, 27, "17.7", 24, 24, 4, 4, "—", 0, 0, 0, 0, ""),
        ("تجميع: القويرة + الديسة", 4, 1, 1, 2, 731, 0, 50, "18.8", 48, 48, 8, 8, "—", 0, 0, 0, 0, "agg")]
XC = {2, 3, 4, 6, 8, 12, 13, 14, 15, 16, 17}


def dist_row(r, total=False):
    cells = "".join(f'<td class="n{" xcol" if i in XC else ""}">{v if not isinstance(v, int) or v < 1000 else f"{v:,}"}</td>'
                    for i, v in enumerate(r[1:18], start=1))
    cells = cells.replace(f'<td class="n">{r[11]}</td>', f'<td class="n"><span class="pill p-bad">{r[11]}</span></td>', 1) if not total else cells
    bar = "" if total else f'<div class="bar"><i style="width:{r[11]/12*100:.0f}%" class="b"></i></div>'
    tags = "agg" if r[18] == "agg" else "base agg"
    act = "" if total else '<span class="row-actions"><a class="btn sm ghost" href="#">المدارس</a></span>'
    hidden = " hidden" if r[18] == "agg" else ""
    needs = ' data-needs="agg"' if r[18] == "agg" else ""
    return (f'<tr data-tags="{tags}"{needs}{hidden}{" class=total" if total else ""}><td>{r[0]}</td>{cells}'
            f'<td style="min-width:110px">{bar}</td><td>{act}</td></tr>')


rows = "".join(dist_row(r) for r in DIST) + dist_row(("مجموع المديرية (دون المسائية)", 10, 4, 3, 3, 1719, 0, 108, "20", 120, 120, 20,
                                                      20, "—", 0, 0, 0, 0, ""), total=True)
chart = "".join(f'<div class="row"><span>{d[0]}</span><div class="stack" role="img" aria-label="{d[0]}: المقرر {d[9]}، العجز {d[11]}">'
                f'<i style="width:{(d[9]-d[11])/48*100:.1f}%;background:var(--brand)">{d[9]-d[11]}</i>'
                f'<i style="width:{d[11]/48*100:.1f}%;background:var(--bad)">{d[11]}</i></div></div>' for d in DIST if d[18] != "agg")
director = f"""
<div class="ph"><div class="t"><div class="crumbs">الإدارة العليا</div><h1>صباح الخير، مدير المديرية</h1>
<div class="sub">السبت 5 كانون الأول 2026 · 6 أمور تنتظر قرارك · آخر تحديث للبيانات قبل 12 دقيقة</div></div>
<div class="actions"><span class="seg"><span class="on">المديرية</span><span>حسب اللواء</span><span>حسب القسم</span></span>
<a class="btn" href="#">{ic('download','i s')}Excel</a><a class="btn" href="#">{ic('print','i s')}طباعة</a></div></div>

<div class="grid g-main">
 <section class="card" aria-labelledby="dec"><div class="hd"><h2 id="dec">يحتاج قرارك</h2><span class="pill p-bad">2 متأخرة</span><a class="small" href="#">الكل</a></div>
 <ul class="todo">
  {todo('alert','bad','عجز 20 معلمًا في 10 مدارس — لا فائض يغطيه في التخصص نفسه','قسم التخطيط · أكبر عجز: الأعمال، التربية الفنية · منذ يومين','افتح الموقف', 'أكبر عجز صافٍ: الأعمال (1)، التربية الفنية (1). يقابله فائض في الزراعة (1) والشعر والتجميل (1). المدارس العشر: عجز 2 وفائض 2 لكل منها. يمكنك توجيه قسم التخطيط بدراسة النقل الداخلي قبل طلب تعيين.', 'وجّه قسم التخطيط')}
  {todo('file','warn','بطاقات تشكيلات 2026/2027 بانتظار الاعتماد (0 من 10 معتمدة)','رئيس قسم التخطيط رفعها · لا مهلة مسجلة في النظام','راجع', 'الاعتماد عند رئيس قسم التخطيط (صلاحية اعتماد البطاقة). يمكنك متابعته من هنا: 10 بطاقات مرفوعة، 0 معتمدة، لا أخطاء في المعاينة.', 'ذكّر رئيس القسم')}
  {todo('swap','warn','طلبات معلمين إضافيين: 0 بانتظار رئيس القسم · 0 معتمدة','تظهر هنا حين يرفعها القسم','—')}
  {todo('build','info','أعمال الأبنية المفتوحة المدرجة في الخطة','قسم الأبنية · مقترحة وقيد التنفيذ','تابع', 'سجل أعمال الأبنية: المقترحة والمدرجة في الخطة وقيد التنفيذ، بحالة كل عمل ومرحلته.', 'اطلع')}
  {todo('shield','ok','جودة البيانات: 0 أخطاء ذات أهمية إدارية','22 سجلًا للمراجعة عند قسم التخطيط — تظهر لك أعدادًا فقط (P-1)','المؤشرات', 'حسب P-1 ترى المؤشرات والأخطاء ذات الأهمية الإدارية. التفاصيل والسجلات عند رئيس القسم المختص.', 'اطلعت')}
  {todo('mail','ok','3 كتب واردة بانتظار التوجيه','الديوان','وجّه', 'اختر القسم المختص لكل كتاب وأضف عبارة توجيه. يصل الكتاب إلى وارد القسم فورًا.', 'وجّه الكتب')}
 </ul></section>
 {ai('لوحة الإدارة العليا · 2026/2027', ['أين أكبر عجز في المعلمين ولماذا؟', 'قارن ألوية المديرية بالعام الماضي', 'ما الذي تغير منذ الأسبوع الماضي؟'], 'المصدر: بطاقات التشكيلات ودليل المدارس · كل رقم برابط إلى مصدره')}
</div>

<div class="grid g4">
 {kpi('الطلبة في المدارس الحكومية', '1,719', 'طالبًا', 'من إحصاءات التخطيط · لا تشمل المسائية', ('flat','—'))}
 {kpi('المدارس العاملة', '10', 'مدارس', '0 مسائية · 1 خاصة خارج المجموع')}
 {kpi('تغطية المعلمين', '120 / 120', '', 'الفعلي من المقرر في البطاقات', None, False, (100,''))}
 {kpi('العجز في المعلمين', '20', 'معلمًا', 'يقابله فائض 20 في تخصصات أخرى', ('down','10 مدارس'), True)}
</div>

<section class="card" aria-labelledby="dist"><div class="hd"><h2 id="dist">الألوية والأقضية</h2>
<span class="seg" data-views="dist"><span class="on" data-view="table">جدول</span><span data-view="chart">رسم</span></span>
<button type="button" class="btn sm" data-cols="dist-t" data-n="18">عرض كل الأعمدة (18)</button><a class="btn sm ghost" href="#">{ic('download','i s')}تصدير</a></div>
<div class="toolbar"><span class="filter on">{ic('filter','i s')}العام: 2026/2027</span><span class="filter" data-f="agg">التجميع حسب القضاء التابع</span></div>
<div data-viewof="dist" data-view="table" style="overflow-x:auto"><table class="tbl" id="dist-t"><thead><tr><th>اللواء / القضاء</th><th class="n">المدارس</th>
<th class="n xcol">ذكور</th><th class="n xcol">إناث</th><th class="n xcol">مختلطة</th><th class="n">الطلبة</th><th class="n xcol">المهنيون</th>
<th class="n">الشعب (المقرة)</th><th class="n xcol">طالب/شعبة</th><th class="n">المقرر</th><th class="n">الفعلي</th><th class="n">العجز</th><th class="n xcol">الفائض</th>
<th class="n xcol">طالب/معلم</th><th class="n xcol">إداريون: المخصص</th><th class="n xcol">المتوفر</th><th class="n xcol">الغرف الصفية</th><th class="n xcol">المختبرات</th><th>حجم العجز</th><th></th></tr></thead>
<tbody>{rows}</tbody></table></div>
<div data-viewof="dist" data-view="chart" hidden><div class="chart" aria-label="المقرر والعجز حسب اللواء">{chart}</div>
<div class="legend"><span><i style="background:var(--brand)"></i>مغطى</span><span><i style="background:var(--bad)"></i>عجز</span></div></div>
<div class="ft muted">جدول واحد بدل ثلاث مرات في V1 (بطاقات الألوية + أشرطة + جدول التفاصيل). كل أعمدة جدول V1 الـ18 متاحة بزر «عرض كل الأعمدة»، والتجميع حسب القضاء التابع بفلتر (DF-05). الطلبة: من إحصاءات التخطيط؛ اللوحة الحالية في Beta تعرض 0 لأن عدد الطلبة في دليل المدارس غير معبأ في البيانات التجريبية.</div></section>

<div class="grid g2">
 <section class="card" aria-labelledby="sp"><div class="hd"><h2 id="sp">أكبر صافي عجز حسب التخصص</h2><a class="small" href="#">العجز والفائض حسب المبحث</a></div><div class="bd">
  <div class="hbar"><span>الأعمال</span><div class="bar"><i class="b" style="width:100%"></i></div><b class="num">1</b></div>
  <div class="hbar"><span>التربية الفنية</span><div class="bar"><i class="b" style="width:100%"></i></div><b class="num">1</b></div>
  <p class="note">أكبر صافي فائض: الزراعة (1)، الشعر والتجميل (1).</p></div></section>
 <section class="card" aria-labelledby="rd"><div class="hd"><h2 id="rd">جاهزية البيانات</h2><span class="pill p-warn">تحتاج متابعة</span></div><div class="bd">
  <div class="hbar"><span>بطاقات التشكيلات</span><div class="bar"><i style="width:100%"></i></div><b class="num">10/10</b></div>
  <div class="hbar"><span>بطاقات معتمدة</span><div class="bar"><i class="w" style="width:2%"></i></div><b class="num">0/10</b></div>
  <div class="hbar"><span>عدد الطلبة في الدليل</span><div class="bar"><i style="width:90%"></i></div><b class="num">9/10</b></div>
  <div class="hbar"><span>ملف الإحصاءات</span><div class="bar"><i style="width:90%"></i></div><b class="num">9/10</b></div></div></section>
</div>
"""
page("director.html", "لوحة الإدارة العليا", "مدير المديرية", DIR_RAIL, "لوحة الإدارة العليا", "م", "مدير المديرية (تجريبي)",
     "الإدارة العليا", "هذه اللوحة", director, nav="demo_dir", answers=[
         {"t": "أكبر عجز صافٍ في الأعمال والتربية الفنية (1 لكل منهما). العجز موزع بالتساوي: 2 في كل مدرسة من العشر، ويقابله فائض 2 في كل مدرسة في تخصصات أخرى. أكبر لواء عجزًا: قصبة العقبة (8) لأنه يضم 4 مدارس.", "s": ["بطاقات التشكيلات 2026/2027", "العجز والفائض حسب المبحث"]},
         {"t": "لا توجد بيانات 2025/2026 في النسخة التجريبية للمقارنة. في النظام تُعرض «مقارنة الأعوام الدراسية» لكل لواء: المدارس والطلبة والشعب والمقرر والعجز.", "s": ["مقارنة الأعوام الدراسية"]},
         {"t": "منذ الأسبوع الماضي: رُفعت 10 بطاقات تشكيلات (0 معتمدة)، وظهرت 22 حالة «الفعلي أقل من المقرر» عند قسم التخطيط، ولم تُسجل طلبات معلمين إضافيين.", "s": ["سجل التدقيق", "مركز جودة البيانات (أعداد فقط)"]}], preserved=[
         ("بطاقات «مكتبي» الثمانية (المراسلات، الإجازة، المغادرة، اسأل النظام…)", "شريط «مكتبي» في القائمة + «يحتاج قرارك» + زر المساعد", "محسنة"),
         ("ستة مؤشرات (الطلبة، المدارس، الكادر، العجز، الشعب، طالب لكل معلم)", "أربعة مؤشرات بهدف ومقارنة؛ الشعب وطالب/معلم في الجدول", "محسنة"),
         ("بطاقات الألوية الأربعة + أشرطة الألوية + جدول التفاصيل", "جدول واحد مع تبديل جدول/رسم وكل الأعمدة", "محسنة"),
         ("المدارس حسب الجنس", "فلتر الجنس + عمود في «كل الأعمدة»", "محسنة"),
         ("أكبر صافي عجز/فائض حسب التخصص", "بطاقة مستقلة بالرابط نفسه", "محفوظة"),
         ("جاهزية البيانات والمتابعة وطلبات الإضافات", "بطاقة الجاهزية + عناصر في «يحتاج قرارك»", "محفوظة"),
         ("المدارس الأعلى عجزًا", "زر «المدارس» في كل صف + ترتيب الجدول", "محسنة"),
         ("تبويبات لوحات الأقسام السبعة", "«حسب القسم» في المبدّل أعلى الصفحة", "محسنة"),
         ("تصدير Excel وطباعة واختيار العام", "أعلى الصفحة وفي كل جدول", "محفوظة"),
         ("101 رابطًا في القائمة الجانبية", "مساحات عمل حسب الدور؛ البحث الشامل Ctrl K يصل لكل صفحة مسموحة", "متغيرة — تحتاج اعتمادك"),
     ])

# ------------------------------------------------------------------ 2. PLN head desk
pln = f"""
<div class="ph"><div class="t"><div class="crumbs">قسم التخطيط التربوي</div><h1>مكتب رئيس قسم التخطيط</h1>
<div class="sub">7 أعمال في طابورك · 2 منها اليوم</div></div>
<div class="actions"><a class="btn primary" href="#">{ic('upload','i s')}استيراد بطاقات</a><a class="btn" href="#">{ic('plus','i s')}إضافة مدرسة</a><a class="btn" href="#">{ic('download','i s')}Excel</a></div></div>

<div class="grid g4">
 {kpi('العجز في المعلمين', '20', '', 'في 10 مدارس · دون المسائية', ('down','أعلى أولوية'), True)}
 {kpi('الفائض', '20', '', 'قابل للنقل داخل التخصص', ('flat','غير موزع'))}
 {kpi('بطاقات معتمدة', '0', '/ 10', 'لا مهلة مسجلة في النظام', None, False, (2,'w'))}
 {kpi('تنبيهات جودة القسم', '22', '', 'الفعلي أقل من المقرر المسجل', ('down','22 سجلًا'))}
</div>

<div class="grid g-main">
 <section class="card" aria-labelledby="q"><div class="hd"><h2 id="q">طابور العمل</h2>
 <span class="seg"><span class="on" data-queue="all">الكل 7</span><span data-queue="approve">يحتاج اعتمادي 3</span><span data-queue="follow">للمتابعة 4</span></span></div>
 <ul class="todo">
  {todo('upload','warn','استيراد بطاقات مرفوع من موظف القسم — بانتظار مراجعتك','معاينة: 10 مدارس · 120 سطرًا · 0 أخطاء · خياران: إكمال الحقول أو الاستبدال الكامل','راجع واستورد', 'أثر التحديث الجزئي: 0 إضافات، 0 تعديلات، 0 إزالات. الأقسام الأخرى: مدارس رافدة ومرافق ومختبرات وغرف صفية تُستورد. البيانات الشخصية: لم يطلبها الموظف (DF-07: الخيار في شاشة الرفع).', 'استورد الآن', q='approve')}
  {todo('file','warn','10 بطاقات تشكيلات بانتظار الاعتماد','افتح كل بطاقة ← اعتماد؛ أو اعتماد جماعي لما لا أخطاء فيه','اعتمد', q='approve')}
  {todo('shield','bad','22 سجلًا: الفعلي أقل من المقرر المسجل','مركز جودة البيانات · PLN-STAFF-002','صحح', q='approve')}
  {todo('users','info','طلبات معلمين إضافيين: 0 بانتظار · 0 معتمدة','تصل من مديري المدارس','—', q='follow')}
  {todo('build','info','طلبات إضافات صفية: 0 بانتظار · 0 معتمدة','تُحال إلى قسم الأبنية بعد اعتمادك','—', q='follow')}
  {todo('school','info','مشاريع مدارس جديدة قيد المتابعة: 0','المدارس الجديدة','—', q='follow')}
  {todo('swap','ok','توزيع التاسع: أكاديمي 0 · مهني 0','يبدأ بعد اعتماد الإحصاءات','افتح', q='follow')}
 </ul></section>
 <div class="grid">
 {ai('مكتب قسم التخطيط · بطاقات 2026/2027', ['أي المدارس عجزها يغطيه فائض قريب؟', 'لماذا يظهر تنبيه «الفعلي أقل من المقرر»؟', 'ماذا يقول الدليل عن مهلة اعتماد البطاقات؟'], 'البيانات: البطاقات والإحصاءات · المعرفة: أدلة قسم التخطيط فقط')}
 <section class="card"><div class="hd"><h2>أدوات القسم</h2></div><div class="bd" style="display:flex;flex-wrap:wrap;gap:8px">
  <a class="tag" href="#">دليل المدارس</a><a class="tag" href="#">ملفات التخطيط</a><a class="tag" href="#">التشكيلات</a><a class="tag" href="#">توزيع التاسع</a>
  <a class="tag" href="#">الإحصائيات</a><a class="tag" href="#">الموقف الفني</a><a class="tag" href="#">مقارنة الأعوام</a><a class="tag" href="#">الإضافات الصفية</a>
  <a class="tag" href="#">المدارس الجديدة</a><a class="tag" href="#">طلبة الصف التاسع</a><a class="tag" href="#">الوارد والصادر</a></div></section>
 </div>
</div>

<section class="card" aria-labelledby="sch"><div class="hd"><h2 id="sch">المدارس حسب العجز</h2><a class="btn sm ghost" href="#">{ic('download','i s')}تصدير</a></div>
<div class="toolbar"><span class="filter on" data-f="def">العجز &gt; 0</span><span class="filter" data-f="girls">مدارس البنات</span><span class="filter" data-f="aqaba">قصبة العقبة</span><span class="filter" data-f="unapproved">البطاقة غير معتمدة</span>
<span class="sp" style="flex:1"></span><span class="search" style="max-width:260px;padding:4px 10px">{ic('search','i s')}اسم أو رقم وزاري</span></div>
<table class="tbl"><thead><tr><th>المدرسة</th><th>اللواء</th><th class="n">الطلبة</th><th class="n">المقرر</th><th class="n">الفعلي</th><th class="n">العجز</th><th class="n">الفائض</th><th>البطاقة</th><th></th></tr></thead><tbody>
""" + "".join(
    f'<tr data-tags="def unapproved{" girls" if "للبنات" in n else ""}{" aqaba" if d == "قصبة العقبة" else ""}"><td><a href="school.html">{n}</a></td><td>{d}</td><td class="n">{st}</td><td class="n">12</td><td class="n">12</td>'
    f'<td class="n"><span class="pill p-bad">2</span></td><td class="n">2</td><td><span class="pill p-warn">غير معتمدة</span></td>'
    f'<td><span class="row-actions"><a class="btn sm" href="#">البطاقة</a> <a class="btn sm ghost" href="#">اعتماد</a></span></td></tr>'
    for n, d, st in [("مدرسة الواحة الأساسية للبنات", "الديسة", 306), ("مدرسة الرمال الأساسية للبنين", "وادي عربة", 244),
                     ("مدرسة الشعاب المرجانية الأساسية للبنات", "قصبة العقبة", 243), ("مدرسة النخيل الأساسية للبنين", "قصبة العقبة", 234),
                     ("مدرسة القمر الأساسية المختلطة", "القويرة", 183)]
) + """</tbody></table><div class="ft muted"><span data-count>5</span> من 10 · الترتيب حسب العجز ثم الطلبة · إجراءات الصف تظهر عند المرور (ودائمًا على الشاشات اللمسية)</div></section>
"""
page("pln-head.html", "مكتب رئيس قسم التخطيط", "رئيس قسم التخطيط", PLN_RAIL, "مكتب القسم", "ر", "رئيس قسم التخطيط (تجريبي)",
     "رئيس القسم", "مكتب القسم", pln, nav="demo_pln_head", answers=[
         {"t": "كل مدرسة فيها عجز 2 وفائض 2 في تخصصات مختلفة، فلا تغطية داخل التخصص نفسه بين المدارس العشر. أقرب تغطية تحتاج نقلًا بين تخصصين متقاربين، وهو قرار يتجاوز القاعدة الحسابية ويُعرض عليك.", "s": ["الموقف الفني", "محاكاة النقل"]},
         {"t": "القاعدة PLN-STAFF-002: سطر تشكيلات فيه «الفعلي» أقل من «المقرر المسجل». في البيانات التجريبية 22 سطرًا. التصحيح من شاشة تشكيلات المدرسة؛ المراجعة لك.", "s": ["مركز جودة البيانات", "تشكيلات المدارس"]},
         {"t": "المعرفة الموثقة لقسم التخطيط مصنفة متخصصة؛ يعرض المساعد النص والمرجع والصفحة فقط إذا وُجد في أدلة القسم، ولا يخترع مهلة.", "s": ["أدلة قسم التخطيط (P-3)"]}], preserved=[
         ("بطاقات «مكتبي» (مراسلات، إجازة، مغادرة، مديرو المدارس، الأبنية)", "القائمة «مكتبي» + طابور العمل", "محسنة"),
         ("«تنبيهات جودة البيانات» (22)", "مؤشر + عنصر في الطابور برابط التصحيح", "محسنة"),
         ("«متاح الآن»: 11 رابطًا لأدوات القسم", "بطاقة «أدوات القسم» + القائمة الجانبية", "محفوظة"),
         ("لوحة قسم التخطيط كاملة (مؤشرات، ألوية، أشرطة، جدول تفاصيل)", "تبويب «لوحة القسم» — بنفس تصميم لوحة الإدارة العليا", "محفوظة"),
         ("طلبات المعلمين الإضافيين والإضافات الصفية والمدارس الجديدة والتاسع", "عناصر في طابور العمل", "محسنة"),
         ("استيراد البطاقات واعتمادها (P-2: الموظف يرفع، الرئيس يستورد)", "زر أساسي + عنصر «بانتظار مراجعتك»", "متغيرة بقرار معتمد (P-2)"),
         ("المدارس الأعلى عجزًا", "جدول بفلاتر وإجراءات صف (البطاقة، اعتماد)", "محسنة"),
         ("تصدير Excel وطباعة واختيار العام", "أعلى الصفحة وفي الجدول", "محفوظة"),
     ])

# ------------------------------------------------------------------ 3. employee
emp = f"""
<div class="ph"><div class="t"><div class="crumbs">شؤون الموظفين · سجل الموظفين</div>
<div style="display:flex;gap:14px;align-items:center"><div class="avatar" style="width:56px;height:56px;font-size:1.3rem">م</div>
<div><h1>موظف تجريبي 04 01 01</h1><div class="sub">الرقم الوزاري SHARED-DEMO-04-01-01 · أنثى · معلمة — الزراعة · <span class="pill p-ok">على رأس عمله</span></div></div></div></div>
<div class="actions"><a class="btn primary" href="#">{ic('edit','i s')}تعديل</a><a class="btn" href="#">{ic('swap','i s')}نقل</a><a class="btn" href="#">{ic('clock','i s')}حركة وظيفية</a>
<a class="btn" href="#">{ic('print','i s')}طباعة</a><a class="btn ghost" href="#" aria-label="المزيد">{ic('more')}سجل مكرر؟</a></div></div>

<div class="grid g4">
 <div class="card kpi"><div class="l">مكان العمل</div><div style="font-weight:600"><a href="#">مدرسة الخليج الثانوية الشاملة للبنات</a></div><div class="d muted">لواء قصبة العقبة · منذ —</div></div>
 <div class="card kpi"><div class="l">الملاك (المركز في التشكيلات)</div><div style="font-weight:600">الزراعة</div><div class="d"><a href="#">ملاكات المدرسة</a></div></div>
 <div class="card kpi"><div class="l">النصاب الأسبوعي</div><div class="v num">— <small>حصة</small></div><div class="d"><span class="pill p-warn">غير مسجل</span></div></div>
 <div class="card kpi" style="flex-direction:row;align-items:center;gap:14px"><div class="ring" style="--p:18"><span>18%</span></div><div><div class="l">اكتمال الملف</div><div class="small">32 حقلًا فارغًا</div><a class="small" href="#">أكمل الآن</a></div></div>
</div>

<div class="grid g-main">
<div class="grid">
 <nav class="tabs" aria-label="أقسام الملف"><a href="#" aria-current="page" data-tab="ov">نظرة عامة</a><a href="#" data-tab="svc">الخدمة<span class="c">1/17</span></a><a href="#" data-tab="per">البيانات الشخصية<span class="c">1/11</span></a>
 <a href="#" data-tab="qual">المؤهل<span class="c">0/3</span></a><a href="#" data-tab="wp">مكان العمل<span class="c">0/5</span></a><a href="#" data-tab="ajyal">أجيال ونموذج المدرسة<span class="c">1/10</span></a><a href="#" data-tab="ret">التقاعد<span class="c">0/3</span></a>
 <a href="#" data-tab="hist">السجل الوظيفي<span class="c">0</span></a></nav>
 <section class="card" data-panel="svc" hidden><div class="hd"><h2>الخدمة</h2><a class="btn sm" href="#">تعديل</a></div><div class="bd"><div class="facts">
  <div class="fact"><div class="k">الحالة</div><div class="vv">على رأس عمله</div></div><div class="fact"><div class="k">الحالة كما وردت</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">تاريخ التعيين</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">الفئة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">الدرجة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">تاريخ الحلول بالدرجة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">الرتبة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">تاريخ الترفيع إلى الرتبة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">علاوة الرتب</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">التصنيف الوظيفي</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">التصنيف الوظيفي الموحد</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">الرتبة الموحدة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">الوظيفة حسب التشكيلات</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">الوظيفة الحالية</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">المسمى حسب موقع الوزارة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">المسمى في المديرية</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">نصاب الحصص الأسبوعي</div><div class="vv missing">غير مسجل</div></div>
 </div></div><div class="ft muted">حقول V1 السبعة عشر كلها هنا، والفارغ معلَّم «غير مسجل» بدل الشرطة.</div></section>
 <section class="card" data-panel="per" hidden><div class="hd"><h2>البيانات الشخصية</h2><span class="pill p-info">تظهر لمن يملك صلاحيتها</span></div><div class="bd"><div class="facts">
  <div class="fact"><div class="k">الجنس</div><div class="vv">أنثى</div></div><div class="fact"><div class="k">الرقم الوطني</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">تاريخ الميلاد</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">العنوان</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">رقم الهاتف 1</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">رقم الهاتف 2</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">البريد الإلكتروني</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">اسم البنك</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">فرع البنك</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">مكان السكن: اللواء/القضاء</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">مكان السكن: المنطقة</div><div class="vv missing">غير مسجل</div></div>
 </div></div></section>
 <section class="card" data-panel="qual" hidden><div class="hd"><h2>المؤهل والتخصص</h2></div><div class="bd"><div class="facts"><div class="fact"><div class="k">آخر مؤهل</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">تخصص آخر مؤهل</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">التخصص</div><div class="vv missing">غير مسجل</div></div></div></div></section>
 <section class="card" data-panel="wp" hidden><div class="hd"><h2>مكان العمل</h2></div><div class="bd"><div class="facts"><div class="fact"><div class="k">مكان العمل كما ورد</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">اللواء كما ورد</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">تاريخ تحديد مكان العمل</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">سبب تحديد مركز العمل</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">في المديرية</div><div class="vv missing">غير مسجل</div></div></div></div></section>
 <section class="card" data-panel="ajyal" hidden><div class="hd"><h2>أجيال ونموذج المدرسة</h2></div><div class="bd"><div class="facts">
  <div class="fact"><div class="k">موجود في أجيال</div><div class="vv">لا</div></div><div class="fact"><div class="k">صفة التعيين</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">المسمى الوظيفي في أجيال</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">المواد المدرسة حسب أجيال</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">الرقم الوزاري في كشف الوزارة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">إداري/معلم حسب المدرسة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">المادة التي يدرسها حسب المدرسة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">الصفوف التي يدرسها حسب المدرسة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">ملاحظات المدرسة</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">آخر تحديث من نموذج المدرسة</div><div class="vv missing">غير مسجل</div></div></div></div></section>
 <section class="card" data-panel="ret" hidden><div class="hd"><h2>التقاعد وملاحظات الوزارة</h2></div><div class="bd"><div class="facts"><div class="fact"><div class="k">رقم كتاب التقاعد</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">تاريخ كتاب التقاعد</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">ملاحظة الوزارة</div><div class="vv missing">غير مسجل</div></div></div></div></section>
 <section class="card" data-panel="hist" hidden><div class="hd"><h2>السجل الوظيفي</h2><a class="btn sm" href="#">إضافة تكليف في مدرسة أخرى</a></div>
 <div class="toolbar"><span class="filter on">الكل</span><span class="filter">التنقلات 0</span><span class="filter">الحركات 0</span><span class="filter">التقارير السنوية 0</span><span class="filter">التكليفات 0</span><span class="filter">التغييرات 0</span></div>
 <div class="bd"><p class="muted">جداول V1 الخمسة (التنقلات، التقارير السنوية، التكليفات في مدارس أخرى، الحركات، سجل التغييرات) بكل أعمدتها، في خط زمني واحد قابل للتصفية. لا سجلات بعد.</p></div></section>
 <div class="grid" data-panel="ov">
 <section class="card"><div class="hd"><h2>المعروف عنه</h2><span class="muted small">الحقول الفارغة مجمعة أدناه بدل صفوف من الشرطات</span></div><div class="bd"><div class="facts">
  <div class="fact"><div class="k">الحالة</div><div class="vv">على رأس عمله</div></div>
  <div class="fact"><div class="k">الجنس</div><div class="vv">أنثى</div></div>
  <div class="fact"><div class="k">مكان العمل</div><div class="vv">مدرسة الخليج الثانوية الشاملة للبنات</div></div>
  <div class="fact"><div class="k">الملاك</div><div class="vv">الزراعة</div></div>
  <div class="fact"><div class="k">الحالة المرضية</div><div class="vv">لا يوجد</div></div>
  <div class="fact"><div class="k">موجود في أجيال</div><div class="vv">لا</div></div>
  <div class="fact"><div class="k">ملاحظات شعبة الكادر</div><div class="vv">SHARED-DEMO-V1</div></div>
 </div></div></section>
 <section class="card"><div class="hd"><h2>ناقص في الملف</h2><span class="pill p-warn">32 حقلًا</span><a class="btn sm" href="#">{ic('edit','i s')}أكمل</a></div><div class="bd"><div class="facts">
  <div class="fact"><div class="k">الخدمة</div><div class="vv missing">تاريخ التعيين، الفئة، الدرجة، الرتبة، التصنيف، الوظيفة الحالية، المسميات (3)، النصاب…</div></div>
  <div class="fact"><div class="k">البيانات الشخصية</div><div class="vv missing">الرقم الوطني، الميلاد، العنوان، الهواتف، البريد، البنك، السكن</div></div>
  <div class="fact"><div class="k">المؤهل</div><div class="vv missing">آخر مؤهل، تخصصه، التخصص</div></div>
  <div class="fact"><div class="k">مكان العمل</div><div class="vv missing">كما ورد، اللواء، تاريخ وسبب التحديد</div></div>
 </div></div></section>
 <section class="card"><div class="hd"><h2>الخط الزمني</h2><span class="muted small">التنقلات والحركات والتقارير والتغييرات معًا</span></div>
 <ul class="timeline"><li><div class="when">05-12-2026</div>أُنشئ السجل من البيانات التجريبية المشتركة</li>
 <li class="warn"><div class="when">—</div>لا تنقلات ولا حركات ولا تقارير سنوية مسجلة بعد · <a href="#">إضافة تكليف في مدرسة أخرى</a></li></ul></section>
 </div>
</div>
 {ai('ملف موظف · يُقرأ ضمن صلاحيتك على البيانات الشخصية', ['ما الحقول الناقصة الإلزامية لهذا الموظف؟', 'هل لهذا الموظف سجل مكرر محتمل؟', 'ما إجراء النقل حسب الدليل؟'], 'لا يعرض المساعد الرقم الوطني ولا الهاتف لمن لا يملك صلاحيتهما')}
</div>
"""
page("employee.html", "ملف الموظف", "رئيس قسم شؤون الموظفين", HR_RAIL, "سجل الموظفين", "ر", "رئيس قسم شؤون الموظفين (تجريبي)",
     "رئيس القسم", "هذا الموظف", emp, [
         ("الأزرار: تعديل، نقل، حركة وظيفية، طباعة، سجل مكرر؟", "رأس الملف بنفس الترتيب", "محفوظة"),
         ("بطاقة «مكان العمل والملاك» والحالة المرضية وملاحظات الكادر", "شريط المؤشرات + «المعروف عنه»", "محسنة"),
         ("الخدمة (17 حقلًا)، البيانات الشخصية (10)، المؤهل (3)، مكان العمل (5)", "تبويبات بعدد الحقول؛ الفارغ مجمع في «ناقص في الملف»", "محسنة"),
         ("أجيال (5) ونموذج المدرسة (5)", "تبويب «أجيال ونموذج المدرسة»", "محفوظة"),
         ("التقاعد وملاحظات الوزارة", "تبويب «التقاعد»", "محفوظة"),
         ("جداول التنقلات، التقارير السنوية، التكليفات في مدارس أخرى (+ إضافة)، الحركات، سجل التغييرات", "تبويبات بعدادات + الخط الزمني الموحد", "محسنة"),
         ("إخفاء البيانات الشخصية عمن لا يملك صلاحيتها", "كما هو، ويطبق على المساعد أيضًا", "محفوظة"),
         ("تبويبات القسم الـ14 أعلى الصفحة", "القائمة الجانبية لمساحة شؤون الموظفين", "محسنة"),
     ])

# ------------------------------------------------------------------ 4. school
school = f"""
<div class="ph"><div class="t"><div class="crumbs">التخطيط · دليل المدارس</div><h1>مدرسة الخليج الثانوية الشاملة للبنات</h1>
<div class="sub">لواء قصبة العقبة · حكومية · إناث · ثانوية شاملة · صباحية · <span class="pill p-ok">عاملة</span> · <span class="tag">تجريبية</span></div></div>
<div class="actions"><a class="btn primary" href="#">{ic('edit','i s')}تعديل</a><a class="btn" href="#">{ic('file','i s')}بطاقة التشكيلات</a>
<a class="btn" href="#">{ic('download','i s')}تصدير</a><a class="btn" href="#">{ic('print','i s')}طباعة</a><a class="btn ghost" href="#" aria-label="المزيد">{ic('more')}</a></div></div>

<div class="grid g4">
 {kpi('الطالبات', '96', '', '6 شعب · 16 طالبة/شعبة')}
 {kpi('المعلمون', '12 / 12', '', 'الفعلي من المقرر', None, False, (100,''))}
 {kpi('العجز', '2', '', 'الزراعة، الشعر والتجميل · يقابله فائض 2', ('down','يحتاج قرار'), True)}
 {kpi('البطاقة', 'غير معتمدة', '', 'مرفوعة 2026/2027', ('flat','بانتظار رئيس القسم'))}
</div>

<nav class="tabs" aria-label="أقسام ملف المدرسة"><a href="#" aria-current="page" data-tab="ov">نظرة عامة</a><a href="#" data-tab="stats">الإحصاءات</a>
<a href="#" data-tab="staff">الكادر<span class="c">12</span></a><a href="#" data-tab="bld">الأبنية والمرافق</a><a href="#" data-tab="req">الطلبات<span class="c">0</span></a><a href="#" data-tab="log">السجل</a></nav>
<section class="card" data-panel="stats" hidden><div class="hd"><h2>الطالبات والشعب — 2026/2027</h2><a class="btn sm ghost" href="#">تصدير</a></div>
<table class="tbl"><thead><tr><th>المصدر</th><th class="n">الطالبات</th><th class="n">الشعب</th><th class="n">طالبة/شعبة</th></tr></thead><tbody>
<tr><td>إحصاءات التخطيط</td><td class="n">96</td><td class="n">6</td><td class="n">16</td></tr></tbody></table>
<div class="ft muted">في النظام: صف لكل مرحلة كما في شاشة الإحصائيات الحالية، مع مقارنة العام السابق.</div></section>
<section class="card" data-panel="staff" hidden><div class="hd"><h2>الكادر العامل في المدرسة (12)</h2><a class="btn sm ghost" href="#">تصدير</a></div>
<table class="tbl"><thead><tr><th>الموظف</th><th>الملاك</th><th>الحالة</th><th></th></tr></thead><tbody>
<tr><td><a href="employee.html">موظف تجريبي 04 01 01</a></td><td>الزراعة</td><td><span class="pill p-ok">على رأس عمله</span></td><td><span class="row-actions"><a class="btn sm ghost" href="#">نقل</a></span></td></tr>
<tr><td colspan="4" class="muted small">… 11 آخرون. الأسماء من سجل الموظفين لمن يملك صلاحية الاطلاع.</td></tr></tbody></table></section>
<section class="card" data-panel="bld" hidden><div class="hd"><h2>الأبنية والمرافق</h2></div><div class="bd"><p class="muted">من بطاقة التشكيلات (الغرف الصفية، المرافق، المختبرات) وسجل أعمال الأبنية. في البيانات التجريبية غير معبأة. بعد إصلاح DF-07/DF-11 تُستورد من البطاقة كما في V1.</p></div></section>
<section class="card" data-panel="req" hidden><div class="hd"><h2>طلبات المدرسة</h2></div><div class="bd"><p class="muted">طلبات المعلمين الإضافيين والإضافات الصفية لهذه المدرسة وحالتها. لا طلبات مسجلة.</p></div></section>
<section class="card" data-panel="log" hidden><div class="hd"><h2>سجل التغييرات</h2></div><ul class="timeline"><li><div class="when">05-12-2026</div>أُنشئت المدرسة من البيانات التجريبية المشتركة</li><li><div class="when">05-12-2026</div>اشتُقت إحصاءات الطلبة من صفوف البطاقة (Beta)</li></ul></section>

<div class="grid g-main" data-panel="ov">
<div class="grid">
 <section class="card"><div class="hd"><h2>بيانات المدرسة</h2><a class="small" href="#">تعديل</a></div><div class="bd"><div class="facts">
  <div class="fact"><div class="k">الرمز الوزاري</div><div class="vv num">DEMO-004</div></div><div class="fact"><div class="k">الرمز الداخلي</div><div class="vv num">SCH-00004</div></div>
  <div class="fact"><div class="k">الجهة</div><div class="vv">حكومية</div></div><div class="fact"><div class="k">المرحلة</div><div class="vv">ثانوية شاملة</div></div>
  <div class="fact"><div class="k">جنس الطلبة / الكادر</div><div class="vv">إناث / إناث</div></div><div class="fact"><div class="k">الفترة</div><div class="vv">صباحية</div></div>
  <div class="fact"><div class="k">المدير(ة)</div><div class="vv missing">غير مسجل</div></div><div class="fact"><div class="k">هاتف المدرسة</div><div class="vv missing">غير مسجل</div></div>
  <div class="fact"><div class="k">اللواء / القضاء</div><div class="vv">قصبة العقبة</div></div><div class="fact"><div class="k">الموقع</div><div class="vv missing">الإحداثيات غير مسجلة</div></div>
  <div class="fact"><div class="k">العنوان</div><div class="vv">عنوان تجريبي</div></div><div class="fact"><div class="k">ملاحظات</div><div class="vv">—</div></div>
 </div></div></section>
 <section class="card"><div class="hd"><h2>الكادر مقابل المقرر حسب التخصص</h2><a class="small" href="#">التشكيلات كاملة</a></div>
 <table class="tbl"><thead><tr><th>التخصص</th><th class="n">المقرر</th><th class="n">الفعلي</th><th class="n">الفرق</th></tr></thead><tbody>
 <tr><td>الزراعة</td><td class="n">4</td><td class="n">3</td><td class="n"><span class="pill p-bad">−1</span></td></tr>
 <tr><td>الشعر والتجميل</td><td class="n">4</td><td class="n">3</td><td class="n"><span class="pill p-bad">−1</span></td></tr>
 <tr><td>الأعمال</td><td class="n">2</td><td class="n">2</td><td class="n"><span class="pill p-mute">0</span></td></tr>
 <tr><td>التربية الفنية والموسيقية والمسرحية</td><td class="n">2</td><td class="n">2</td><td class="n"><span class="pill p-mute">0</span></td></tr>
 <tr><td>العلوم الحياتية</td><td class="n">0</td><td class="n">1</td><td class="n"><span class="pill p-info">+1</span></td></tr>
 <tr><td>اللغة العربية</td><td class="n">0</td><td class="n">1</td><td class="n"><span class="pill p-info">+1</span></td></tr>
 <tr class="total"><td>المجموع</td><td class="n">12</td><td class="n">12</td><td class="n">عجز 2 · فائض 2</td></tr></tbody></table></section>
</div>
<div class="grid">
 {ai('ملف مدرسة الخليج الثانوية الشاملة للبنات', ['من المعلمون الذين يغطون عجز الأعمال من مدارس قريبة؟', 'لخص وضع المدرسة لمدير المديرية', 'ما المطلوب لاعتماد بطاقتها؟'], 'المصدر: دليل المدارس والبطاقات · هواتف المديرين لمن يملك صلاحيتها')}
 <section class="card"><div class="hd"><h2>إجراءات أخرى</h2></div><div class="bd" style="display:flex;flex-direction:column;gap:8px">
  <a class="btn" href="#">{ic('users','i s')}طلب معلم إضافي</a><a class="btn" href="#">{ic('build','i s')}طلب إضافة صفية</a>
  <hr style="border:0;border-top:1px solid var(--line);width:100%"><a class="btn danger" href="#" data-confirm-name="مدرسة الخليج الثانوية الشاملة للبنات" data-consequence="تُحذف المدرسة من الدليل، بالشروط والصلاحية نفسها كما في V1.">{ic('trash','i s')}حذف المدرسة…</a>
  <span class="xs muted">الحذف بعيد عن التصدير، لمن يملك صلاحيته فقط، ويطلب كتابة اسم المدرسة، ويُسجَّل في سجل التدقيق (DF-06).</span></div></section>
</div></div>
"""
page("school.html", "ملف المدرسة", "رئيس قسم التخطيط", PLN_RAIL, "دليل المدارس", "ر", "رئيس قسم التخطيط (تجريبي)",
     "رئيس القسم", "هذه المدرسة", school, [
         ("قائمة «المفتاح/القيمة» لكل حقول المدرسة", "بطاقة «بيانات المدرسة» بكل الحقول، والفارغ معلَّم «غير مسجل»", "محسنة"),
         ("تعديل، تصدير، طباعة", "رأس الصفحة", "محفوظة"),
         ("حذف المدرسة (كان بجانب التصدير)", "منفصل في «إجراءات أخرى» مع تأكيد", "محسنة"),
         ("حقول الملاحظات النصية الفارغة", "ضمن «بيانات المدرسة» والتعديل", "محفوظة"),
         ("الربط بالتشكيلات والإحصاءات والكادر", "تبويبات بعدادات + جدول المقرر/الفعلي", "محسنة"),
         ("الموقع والخريطة", "حقل «الموقع» برابط الخريطة", "محفوظة"),
         ("هاتف المدير (لمن يملك الصلاحية)", "كما هو", "محفوظة"),
     ])

# ------------------------------------------------------------------ 5. data quality
dq_rows = [
    ("PLN-STAFF-002", "الفعلي أقل من المقرر المسجّل", "التخطيط", "للمراجعة", 22, "رئيس القسم", "p-warn"),
    ("PLN-STAFF-001", "المقرر أو الفعلي غائب من سطر التشكيلات", "التخطيط", "للمراجعة", 0, "رئيس القسم", "p-ok"),
    ("PLN-CLASS-001", "صف فيه طلبة فعليون بلا شعب مسجّلة", "التخطيط", "للمراجعة", 0, "رئيس القسم", "p-ok"),
    ("PLN-ENR-001", "إحصائية فيها طلبة بلا شعب مسجّلة", "التخطيط", "للمراجعة", 0, "رئيس القسم", "p-ok"),
]
rows = "".join(
    f'<tr><td class="num xs muted">{c}</td><td><b style="font-weight:600">{t}</b></td><td>{d}</td><td><span class="pill {p}">{s if n else "سليم"}</span></td>'
    f'<td class="n">{n}</td><td>{who}</td><td><span class="row-actions">{('<a class="btn sm" href="#" data-drawer="recs-' + c + '">السجلات</a>') if n else ''} <a class="btn sm ghost" href="#">القاعدة</a></span></td></tr>'
    for c, t, d, s, n, who, p in dq_rows)
dq = f"""
<div class="ph"><div class="t"><div class="crumbs">الجودة</div><h1>مركز جودة البيانات</h1>
<div class="sub">ترى ما يخص قسمك ومهامك فقط (P-1) · العرض لا يمنح التعديل · آخر فحص قبل 12 دقيقة</div></div>
<div class="actions"><span class="seg"><span class="on">قسمي</span></span><a class="btn" href="#">{ic('download','i s')}Excel</a></div></div>

<div class="grid g4">
 {kpi('سجلات تحتاج مراجعة', '22', '', 'في قاعدة واحدة من 4 قواعد للقسم', ('down','PLN-STAFF-002'), True)}
 {kpi('أخطاء', '0', '', 'الأخطاء وحدها تظهر لمدير المديرية', ('up','سليم'))}
 {kpi('قواعد سليمة', '3', '/ 4', 'لا سجلات مخالفة')}
 {kpi('روجعت', '0', '/ 22', 'المراجعة لرئيس القسم ومركز الجودة', None, False, (2,'w'))}
</div>

<div class="grid g-main">
<section class="card" aria-labelledby="rules"><div class="hd"><h2 id="rules">القواعد ونتائجها</h2></div>
<div class="toolbar"><span class="filter on">القسم: التخطيط</span><span class="filter">الخطورة</span><span class="filter">لها سجلات فقط</span></div>
<table class="tbl"><thead><tr><th>الرمز</th><th>القاعدة</th><th>القسم</th><th>الحالة</th><th class="n">السجلات</th><th>المراجِع</th><th></th></tr></thead><tbody>{rows}</tbody></table>
<div class="ft muted">«السجلات» تفتح درجًا جانبيًا بالسجلات، وزر «صحح» يذهب إلى شاشة القسم المختصة. لا تعديل من هنا.</div></section>
<template id="recs-PLN-STAFF-002" data-title="PLN-STAFF-002 · 22 سجلًا"><ul class="todo"><li><div class="ic warn">{ic("school")}</div><div><b>مدرسة الخليج الثانوية الشاملة للبنات: الزراعة 3 من 4</b><div class="meta">سطر تشكيلات: الفعلي أقل من المقرر</div></div><a class="btn sm" href="#">صحح</a></li><li><div class="ic warn">{ic("school")}</div><div><b>مدرسة الخليج الثانوية الشاملة للبنات: الشعر والتجميل 3 من 4</b><div class="meta">سطر تشكيلات: الفعلي أقل من المقرر</div></div><a class="btn sm" href="#">صحح</a></li><li><div></div><div class="muted small">… 20 سجلًا آخر في المدارس العشر</div><span></span></li></ul>
<div class="bd"><button type="button" class="btn sm primary">تمت المراجعة</button> <span class="muted xs">لرئيس القسم فقط (P-1)</span></div></template>
<div class="grid">
 <section class="card"><div class="hd"><h2>درج السجلات — PLN-STAFF-002</h2><span class="pill p-warn">22</span></div>
 <ul class="todo">
  {todo('school','warn','مدرسة الواحة الأساسية للبنات','سطر تشكيلات: الفعلي أقل من المقرر','صحح')}
  {todo('school','warn','مدرسة الرمال الأساسية للبنين','سطر تشكيلات: الفعلي أقل من المقرر','صحح')}
  {todo('school','warn','مدرسة القمر الأساسية المختلطة','سطر تشكيلات: الفعلي أقل من المقرر','صحح')}
 </ul><div class="ft"><a class="btn sm primary" href="#">{ic('check','i s')}تمت المراجعة</a> <span class="muted xs">لرئيس القسم فقط</span></div></section>
 {ai('مركز جودة البيانات · نطاق قسم التخطيط', ['لماذا ظهرت هذه السجلات؟', 'ما أسرع طريقة لتصحيحها؟'], 'يقرأ القواعد والسجلات ضمن نطاقك فقط')}
</div></div>
"""
page("data-quality.html", "مركز جودة البيانات", "رئيس قسم التخطيط", PLN_RAIL, "جودة بيانات القسم", "ر", "رئيس قسم التخطيط (تجريبي)",
     "رئيس القسم", "جودة بيانات قسمي", dq, [
         ("جدول المؤشرات حسب القاعدة", "جدول «القواعد ونتائجها» بفلاتر", "محسنة"),
         ("قائمة السجلات وروابط التصحيح", "درج جانبي برابط «صحح» إلى شاشة القسم", "محسنة"),
         ("نموذج المراجعة", "زر «تمت المراجعة» لمن يملكها فقط (P-1)", "متغيرة بقرار معتمد (P-1)"),
         ("رسالة «عدد فقط» لمن يرى المؤشر دون السجلات", "كما هي", "محفوظة"),
         ("تصدير Excel", "أعلى الصفحة", "محفوظة"),
     ])

# ------------------------------------------------------------------ index: before / after
PAIRS = [("director", "dir_home", "لوحة الإدارة العليا"), ("pln-head", "pln_head_home", "مكتب رئيس قسم التخطيط"),
         ("employee", "employee_profile", "ملف الموظف"), ("school", "school_profile", "ملف المدرسة"),
         ("data-quality", "data_quality_pln", "مركز جودة البيانات")]
WHY = {
    "director": ["«يحتاج قرارك» أولًا: ستة أمور مرتبة بالأولوية بدل ثماني بطاقات روابط", "أرقام الألوية تظهر مرة واحدة بدل ثلاث", "كل مؤشر بهدف ومقارنة وسياق", "القائمة حسب الدور بدل 101 رابط"],
    "pln-head": ["طابور عمل: ما ينتظر اعتمادك (استيراد البطاقات، الاعتماد، الجودة) بإجراء واحد", "جدول مدارس بفلاتر وإجراءات صف", "أدوات القسم في مكان واحد"],
    "employee": ["رأس هوية بحالة ومكان عمل بدل 9 بطاقات متساوية", "حلقة اكتمال + «ناقص في الملف» بدل 40 شرطة", "تبويبات بعدادات وخط زمني بدل 5 جداول فارغة"],
    "school": ["مؤشرات المدرسة أعلى الصفحة: الطلبة، الكادر، العجز، البطاقة", "تبويبات للتشكيلات والكادر والأبنية والجودة", "الحذف مفصول عن التصدير"],
    "data-quality": ["مؤشرات بالخطورة والنطاق", "القواعد بجدول مفلتر ودرج سجلات", "المراجعة لمن يملكها فقط (P-1)"],
}
METRICS = json.loads((HERE / "data" / "metrics.json").read_text(encoding="utf-8")) if (HERE / "data" / "metrics.json").exists() else {}
TRY = {
    "director": ["اضغط Ctrl K (أو مربع البحث) واكتب «إجازة» أو «الخليج»: كل وظائفك الـ96 وكل سجل في متناولك", "افتح «وجّه قسم التخطيط» في «يحتاج قرارك» ونفّذه دون مغادرة الصفحة، ثم «تراجع»", "بدّل «جدول/رسم» واضغط «عرض كل الأعمدة (18)» وفلتر «التجميع حسب القضاء التابع»", "اضغط سؤالًا في المساعد لترى الإجابة بمصادرها"],
    "pln-head": ["بدّل الطابور بين «يحتاج اعتمادي» و«للمتابعة»", "افتح «راجع واستورد»: ملخص المعاينة (ومنه DF-07) داخل الطابور", "فلتر جدول المدارس: «مدارس البنات»، «قصبة العقبة»"],
    "employee": ["تنقّل بين التبويبات: كل حقول V1 (17+11+3+5+10+3) بعدّاد «المعبأ/الكل»", "«ناقص في الملف» يجمع 32 حقلًا فارغًا بدل 46 شرطة"],
    "school": ["تبويب «الكادر» و«الإحصاءات» و«السجل»", "«حذف المدرسة…»: يطلب كتابة اسم المدرسة (DF-06)"],
    "data-quality": ["«السجلات» في القاعدة PLN-STAFF-002 تفتح درجًا جانبيًا", "المراجعة لرئيس القسم فقط (P-1)"],
}


def metric_rows(k):
    m = METRICS.get(k)
    if not m:
        return ""
    b, a = m["before"], m["after"]
    return (f'<table class="tbl small"><thead><tr><th>مقياس (قيس آليًا عند 1440)</th><th class="n">الحالية</th><th class="n">المقترح</th></tr></thead><tbody>'
            f'<tr><td>روابط القائمة الجانبية الظاهرة</td><td class="n">{b["navLinks"]}</td><td class="n">{a["navLinks"]} + البحث الشامل لكل الوظائف</td></tr>'
            f'<tr><td>خانات «—» الظاهرة</td><td class="n">{b["dashes"]}</td><td class="n">{a["dashes"]}</td></tr>'
            f'<tr><td>طول الصفحة (بكسل)</td><td class="n">{b["height"]:,}</td><td class="n">{a["height"]:,}*</td></tr></tbody></table>'
            f'<p class="xs muted">* يشمل جدول «ما حُفظ من V1» (نحو 600 بكسل) الخاص بالنموذج. الحالية: صفحة Beta الحقيقية {b["url"]} بحساب تجريبي.</p>')


cards = "".join(f"""<section class="card" id="{a}"><div class="hd"><h2>{t}</h2><a class="btn sm primary" href="{a}.html">افتح النموذج التفاعلي</a></div>
<div class="bd grid g2 cmp"><figure><figcaption class="small muted">قبل — الشاشة الحالية في Beta</figcaption><div class="frame" tabindex="0" role="region" aria-label="قبل: {t}" data-sync="{a}"><img src="before/{b}.png" alt="لقطة {t} الحالية" loading="lazy"></div></figure>
<figure><figcaption class="small muted">بعد — الاتجاه المقترح</figcaption><div class="frame" tabindex="0" role="region" aria-label="بعد: {t}" data-sync="{a}"><img src="shots/{a}-1440.png" alt="لقطة {t} المقترحة" loading="lazy"></div></figure></div>
<div class="bd grid g2" style="padding-top:0"><div><h3>ما الذي تغيّر في طريقة العمل</h3><ul>{''.join(f'<li>{w}</li>' for w in WHY[a])}</ul><h3>جرّب في النموذج</h3><ul>{''.join(f'<li>{w}</li>' for w in TRY[a])}</ul></div>
<div>{metric_rows(a)}</div></div></section>""" for a, b, t in PAIRS)
SHIFTS = [("من روابط إلى عمل", "كل صفحة تبدأ بما ينتظرك، وتنفّذه في مكانه، مع «تراجع» وتسجيل في سجل التدقيق. لا ثماني بطاقات روابط."),
          ("كل شيء على بُعد بحث", "Ctrl K يصل إلى كل وظيفة تملك صلاحيتها (96 للمدير، كما في قائمته الحالية) وإلى كل مدرسة وموظف. القائمة حسب الدور لا تخفي شيئًا (شرط DF-04)."),
          ("الرقم مرة واحدة", "أرقام الألوية في جدول واحد بكل أعمدة V1 الـ18 وتبديل جدول/رسم، بدل تكرارها ثلاث مرات (شرط DF-05)."),
          ("الملف يقول ما ينقصه", "حلقة اكتمال وقائمة «ناقص في الملف» بدل جدران الشرطات؛ كل حقل V1 في تبويبه بعدّاد."),
          ("المساعد يعرف أين أنت", "أسئلة جاهزة من سياق الصفحة، وإجابة بمصادرها، وضمن صلاحيتك فقط (P-3)."),
          ("الإجراء الخطِر محمي", "الحذف مفصول، ويطلب كتابة الاسم، ويُسجَّل في سجل التدقيق (شرط DF-06).")]
shifts = "".join(f'<div class="card kpi"><div class="l">{i+1}</div><b>{h}</b><div class="small">{d}</div></div>' for i, (h, d) in enumerate(SHIFTS))
(HERE / "index.html").write_text(f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>إعادة تصميم تجربة الاستخدام — قبل وبعد</title><link rel="stylesheet" href="rd.css">
<style>.cmp figure{{margin:0}} .frame{{height:560px;overflow:auto;border:1px solid var(--line);border-radius:10px;background:#fff}} .frame img{{width:100%;display:block}}
.toc{{display:flex;gap:8px;flex-wrap:wrap}} h3{{margin:.6rem 0 .3rem}}</style></head><body><main class="page" style="margin:auto">
<div class="ph"><div class="t"><div class="crumbs">AqabaIMS V2 · للاعتماد</div><h1>إعادة تصميم تجربة الاستخدام: قبل وبعد</h1>
<div class="sub">خمس شاشات تفاعلية ببيانات النسخة التجريبية · كل شاشة تنتهي بجدول «ما حُفظ من V1» · لا تعمل الأزرار على بيانات حقيقية</div></div></div>
<nav class="toc" aria-label="الشاشات">{''.join(f'<a class="btn sm" href="#{a}">{t}</a>' for a, b, t in PAIRS)}</nav>
<section aria-labelledby="sh"><h2 id="sh" style="margin-bottom:10px">ستة تحولات في طريقة العمل، لا إعادة ترتيب</h2><div class="grid g3">{shifts}</div></section>
<p class="note">التمرير في الإطارين متزامن. افتح كل نموذج لتجربته: البحث الشامل (Ctrl K)، الطابور، الفلاتر، التبويبات، الدرج، تأكيد الحذف، والمساعد.</p>
{cards}
<p class="xs muted">قبل: لقطات من Beta (فرع التكامل التجريبي) بحسابات تجريبية. بعد: النماذج نفسها في هذا المجلد. المقاييس من data/metrics.json.</p>
</main>
<script>document.querySelectorAll('.frame').forEach(function(f){{f.addEventListener('scroll',function(){{var r=f.scrollTop/((f.scrollHeight-f.clientHeight)||1);
document.querySelectorAll('.frame[data-sync="'+f.dataset.sync+'"]').forEach(function(o){{if(o!==f&&!o._s){{o._s=1;o.scrollTop=r*(o.scrollHeight-o.clientHeight);setTimeout(function(){{o._s=0}},30)}}}})}})}});</script>
</body></html>""", encoding="utf-8")
import re as _re


def _plain(x):
    return _re.sub(r"<[^>]+>", "", str(x)).replace("|", "\\|").strip()


md = ["# ما حُفظ من V1 في كل شاشة من شاشات إعادة التصميم", "",
      "سجل مراجعة (قرار اعتماد التصميم 2026-12-05، البند 11): هذه الجداول دليل تدقيق، ولا تظهر في صفحات العمل اليومية.",
      "يُولَّد من `design-v2-preview/redesign/build.py`، ويُحفظ في وثائق المشروع وفي مصفوفة التتبع.", ""]
for title, rows in PRESERVED:
    md += [f"## {title}", "", "| العنصر في V1 | مكانه في التصميم الجديد | الحالة |", "|---|---|---|"]
    md += [f"| {_plain(a)} | {_plain(b)} | {_plain(c)} |" for a, b, c in rows] + [""]
(HERE / "V1_PRESERVATION_BY_SCREEN.md").write_text("\n".join(md), encoding="utf-8")
print("built", len(PAIRS), "pages + index")
