"""Build Resume.docx — the public resume served as Resume.pdf on fsmirne.github.io.

Positioning: Principal Solutions Architect, senior engineering leader, and hands-on data/fraud
platform architect — combining strategic enterprise account leadership ($15M ARR at Sardine.ai)
and org leadership (40-person org, budget, roadmap) with personally-written reference
implementations, canonical data models, and LLM-assisted engineering. Self-contained.
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import nsdecls
from docx.oxml import parse_xml

FONT_BODY = "Calibri"
COLOR_BLACK = RGBColor(0x00, 0x00, 0x00)
COLOR_DARK_GRAY = RGBColor(0x33, 0x33, 0x33)


def set_run_font(run, size, bold=False, italic=False, color=COLOR_BLACK, small_caps=False):
    run.font.name = FONT_BODY
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    if small_caps:
        run.font.small_caps = True


def add_bottom_border(paragraph):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        '  <w:bottom w:val="single" w:sz="4" w:space="1" w:color="999999"/>'
        '</w:pBdr>'
    )
    pPr.append(pBdr)


def set_paragraph_spacing(paragraph, before=0, after=0, line=None):
    pf = paragraph.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if line:
        pf.line_spacing = Pt(line)


def add_section_heading(doc, text):
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=10, after=4)
    run = p.add_run(text.upper())
    set_run_font(run, 12, bold=True, small_caps=True, color=COLOR_DARK_GRAY)
    add_bottom_border(p)
    return p


def add_job_header(doc, title, company, date_range, location):
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=8, after=2)
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Inches(6.5), WD_ALIGN_PARAGRAPH.RIGHT)
    run_title = p.add_run(title)
    set_run_font(run_title, 11, bold=True)
    run_sep = p.add_run(" — ")
    set_run_font(run_sep, 11)
    run_company = p.add_run(company)
    set_run_font(run_company, 11, bold=True)
    run_loc = p.add_run(f", {location}")
    set_run_font(run_loc, 11, italic=True, color=COLOR_DARK_GRAY)
    run_tab = p.add_run("\t")
    set_run_font(run_tab, 11)
    run_date = p.add_run(date_range)
    set_run_font(run_date, 11, color=COLOR_DARK_GRAY)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.clear()
    run = p.add_run(text)
    set_run_font(run, 10)
    set_paragraph_spacing(p, before=1, after=1)
    pf = p.paragraph_format
    pf.left_indent = Inches(0.35)
    pf.first_line_indent = Inches(-0.2)
    return p


def add_skill_group(doc, label, items):
    """A single 'Label: item, item, item' line — readable and ATS-friendly."""
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=1, after=1)
    run = p.add_run(f"{label}: ")
    set_run_font(run, 10, bold=True)
    run = p.add_run(", ".join(items))
    set_run_font(run, 10)
    return p


def build():
    doc = Document()

    for section in doc.sections:
        section.top_margin = Cm(1.25)
        section.bottom_margin = Cm(1.25)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    style = doc.styles["Normal"]
    style.font.name = FONT_BODY
    style.font.size = Pt(10)
    style.font.color.rgb = COLOR_BLACK
    style.paragraph_format.space_after = Pt(0)
    style.paragraph_format.space_before = Pt(0)

    # ═══════════════════════════════════════════
    # 1. HEADER
    # ═══════════════════════════════════════════
    p_name = doc.add_paragraph()
    p_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(p_name, after=2)
    run = p_name.add_run("Flavio Smirne")
    set_run_font(run, 20, bold=True)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(p_title, after=2)
    run = p_title.add_run("Principal Solutions Architect  ·  Senior Engineering Leader  ·  Data & Fraud Platforms")
    set_run_font(run, 11, bold=True, small_caps=True, color=COLOR_DARK_GRAY)

    p_contact = doc.add_paragraph()
    p_contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(p_contact, after=4)
    run = p_contact.add_run("Orlando Metropolitan Area, FL  |  flavio@smirne.com  |  linkedin.com/in/smirne  |  smirne.com")
    set_run_font(run, 10, color=COLOR_DARK_GRAY)

    # ═══════════════════════════════════════════
    # 2. PROFESSIONAL SUMMARY
    # ═══════════════════════════════════════════
    add_section_heading(doc, "Professional Summary")

    p = doc.add_paragraph()
    set_paragraph_spacing(p, after=2)
    summary = (
        "Principal Solutions Architect, senior engineering leader, and hands-on architect with 20+ years building data platforms, real-time fraud and risk decisioning systems, and large-scale analytics architectures across banking, financial services, retail, e-commerce, and insurance. "
        "Currently owns end-to-end technical integration and strategic account management for $15M in annual revenue at Sardine.ai across Tier-1 banks, wealth management, financial services, retail, SaaS, and crypto clients in the US and Canada. "
        "Previously led a 40-person engineering organization at Appriss Retail — authoring the canonical enterprise data model underpinning ~40% of U.S. omnichannel transactions and cutting client onboarding timelines by 40% with custom LLM tooling — transformed GameStop's e-commerce fraud function (reducing fraud by 68%), and spent eight years at Accertify (American Express) architecting real-time global fraud platforms."
    )
    run = p.add_run(summary)
    set_run_font(run, 10)

    # ═══════════════════════════════════════════
    # 3. CORE EXPERTISE
    # ═══════════════════════════════════════════
    add_section_heading(doc, "Core Expertise")

    for label, items in [
        ("Leadership & Commercial", [
            "$15M ARR Strategic Account Management", "Engineering Org Leadership (Managing Managers)",
            "Executive (C-Level) Partnership", "Budget & Roadmap Ownership", "Vendor & Technology Evaluation",
        ]),
        ("Solutions & Enterprise Architecture", [
            "Enterprise Data & Integration Architecture", "API & Event-Driven Systems",
            "Technical Scoping & POCs", "Data Modeling & Governance", "Platform Modernization",
        ]),
        ("Fraud, Identity & AI/ML", [
            "Real-Time Fraud & Risk Decisioning", "Account Takeover (ATO) & Scams", "Device & Behavioral Intelligence",
            "AML/KYC & Compliance", "AI/ML Enablement & LLM-Assisted Engineering",
        ]),
        ("Data Platforms & Languages", [
            "Snowflake", "dbt", "GCP BigQuery", "Azure Data Platforms", "PostgreSQL", "SQL Server",
            "Python", "C#/.NET", "SQL", "JavaScript", "REST APIs", "Tableau / Power BI / Splunk",
        ]),
    ]:
        add_skill_group(doc, label, items)

    # ═══════════════════════════════════════════
    # 4. WORK EXPERIENCE
    # ═══════════════════════════════════════════
    add_section_heading(doc, "Work Experience")

    # ── Sardine.ai ──
    add_job_header(doc, "Principal Solutions Architect", "Sardine.ai", "08/2026 – Present", "Berkeley, CA (Remote)")
    for b in [
        "Own technical integration and strategic account management for $15M in annual revenue across Tier-1 banking, wealth management, financial services, retail, SaaS, and crypto clients in the US and Canada.",
        "Serve as the primary technical architect and trusted advisor across diverse enterprise verticals — guiding API integration, real-time fraud and risk decisioning workflows, and platform configuration from onboarding through production expansion.",
        "Partner directly with client engineering, fraud, and risk leadership alongside internal product and commercial teams to solve complex integration challenges, accelerate time-to-value, and drive account retention and growth.",
    ]:
        add_bullet(doc, b)

    # ── Appriss Retail ──
    add_job_header(doc, "Senior Director of Implementation", "Appriss Retail", "12/2024 – 08/2026", "Irvine, CA (Remote)")
    for b in [
        "Led a 40-person engineering organization through 8 direct reports (4 engineering managers, QA manager, Director of Data Engineering, product owner, scrum master) — owning hiring, talent development, budget, and the multi-year platform roadmap.",
        "Owned enterprise technical architecture and data strategy across POS and e-commerce data spanning $1T+ in annual transactions and ~250M unique customer identifiers (~40% of U.S. omnichannel transactions across 60+ of the top 100 U.S. retailers).",
        "Architected the Appriss Retail Data Model v3 (ARDM v3) and personally wrote the first live-validated POS and e-commerce reference parsers — establishing the canonical foundation and governance standards for analytics, fraud detection, and AI/ML decisioning.",
        "Led the re-architecture of the enterprise ingestion platform from Azure/Python feeding Greenplum MPP to a Snowflake/dbt ELT ecosystem, separating storage from compute to scale elastically across all clients.",
        "Built an LLM-backed data discovery tool that auto-generated schema analysis and working ARDM v3 conversion prototypes — cutting client implementation timelines by 40%.",
    ]:
        add_bullet(doc, b)

    # ── GameStop ──
    add_job_header(doc, "Director, E-Commerce Fraud", "GameStop", "03/2022 – 12/2024", "Grapevine, TX (Remote)")
    for b in [
        "Owned the e-commerce fraud function end to end — strategy, technology, operations, and budget — leading the organization through two fraud managers and reporting performance directly to the CFO, CISO, and CTO.",
        "Re-architected the global fraud platform around an ML-first real-time decisioning model, relegating the legacy rules engine to a thin policy layer and reducing the fraud rate by 68%.",
        "Architected the fraud analytics and reporting platform on GCP BigQuery, Amazon S3, and REST integrations, enabling data-driven decisioning across fraud, finance, and executive leadership.",
        "Personally built the .NET tooling that automated bulk fraud resolution (integrated with Accertify) and the GameStop Dispute Management System powering all C-suite fraud and chargeback reporting.",
    ]:
        add_bullet(doc, b)

    # ── Accertify ──
    add_job_header(doc, "Solution Productization Architect", "Accertify (American Express)", "01/2014 – 03/2022", "Itasca, IL")
    for b in [
        "Designed the airline data model from the ground up — powering fraud systems for 8 of the 10 largest global airlines (United, Delta, Southwest, Air France-KLM) — and defined the retail and ticketing vertical models deployed to every Accertify client globally.",
        "Architected highly available enterprise fraud platforms sustaining 50M+ transactions and $6B+ in processed volume on a single Black Friday with zero downtime; recipient of the American Express President's Award (top 1% global performance).",
        "Re-engineered core fraud detection algorithms, built payment-gateway and identity-verification API integrations, and architected self-service analytics platforms driving client retention and new-business acquisition.",
    ]:
        add_bullet(doc, b)

    # ── State Farm ──
    add_job_header(doc, "Lead Developer, Data & Mobile Platforms", "State Farm Insurance", "04/2008 – 01/2014", "Bloomington, IL")
    for b in [
        "Designed the central data aggregation API layer orchestrating all data requests across mobile and web applications, and led development of State Farm Pocket Agent for Windows Phone.",
    ]:
        add_bullet(doc, b)

    # ── Realinked ──
    add_job_header(doc, "CTO", "Realinked.com", "02/2010 – 08/2011", "Chicago, IL")
    for b in [
        "Designed the company's end-to-end technology architecture from zero — data platform, analytics infrastructure, and integration framework — scaling it through profitability to a successful exit.",
    ]:
        add_bullet(doc, b)

    # ── Wolfram ──
    add_job_header(doc, "Software Engineering Manager", "Wolfram Research", "03/2004 – 04/2008", "Champaign, IL")
    for b in [
        "Managed Mathematica's Import/Export team across dozens of file formats; personally authored multiple importers and the core Rasterize function still central to the product today.",
    ]:
        add_bullet(doc, b)

    # ═══════════════════════════════════════════
    # 5. SELECTED PROJECTS
    # ═══════════════════════════════════════════
    add_section_heading(doc, "Selected Projects")

    p_proj = doc.add_paragraph()
    set_paragraph_spacing(p_proj, before=4, after=2)
    run = p_proj.add_run("Hypercube — Quantitative Options Analytics & Execution Engine")
    set_run_font(run, 10.5, bold=True)
    run = p_proj.add_run("  (C# / .NET 10, SQLite, REST/gRPC APIs)")
    set_run_font(run, 10, italic=True, color=COLOR_DARK_GRAY)

    for b in [
        "Architected an end-to-end options analytics, market-structure intelligence, and automated execution engine featuring 2D dealer gamma (GEX) and vanna (VEX) exposure heatmaps, intraday 0DTE regime classification, live IV surface calibration, and multi-leg time-decay and roll-credit modeling.",
        "Built a real-NBBO minute-level historical backtester with open-interest tracking, a calibrated trading-time clock, AI-assisted trade proposal scoring, dynamic risk management, and direct broker API execution (Webull & Schwab), backed by an extensive automated test suite.",
    ]:
        add_bullet(doc, b)

    # ═══════════════════════════════════════════
    # 6. EDUCATION
    # ═══════════════════════════════════════════
    add_section_heading(doc, "Education")

    for degree, school, year, note in [
        ("Bachelor of Science, Computer Engineering", "University of Illinois, Champaign-Urbana", "2003", "Dean's List"),
        ("Civil Engineering (Transferred to UIUC)", "University of São Paulo (USP), São Carlos, SP, Brazil", "1999", ""),
    ]:
        p = doc.add_paragraph()
        set_paragraph_spacing(p, before=2, after=2)
        tab_stops = p.paragraph_format.tab_stops
        tab_stops.add_tab_stop(Inches(6.5), WD_ALIGN_PARAGRAPH.RIGHT)
        run = p.add_run(degree)
        set_run_font(run, 10, bold=True)
        run = p.add_run(f" — {school}")
        set_run_font(run, 10)
        if note:
            run = p.add_run(f" ({note})")
            set_run_font(run, 10, italic=True, color=COLOR_DARK_GRAY)
        run = p.add_run(f"\t{year}")
        set_run_font(run, 10, color=COLOR_DARK_GRAY)

    # ═══════════════════════════════════════════
    # 6. LANGUAGES
    # ═══════════════════════════════════════════
    add_section_heading(doc, "Languages")

    p = doc.add_paragraph()
    set_paragraph_spacing(p, after=4)
    run = p.add_run("English  |  Portuguese  |  Spanish")
    set_run_font(run, 10)

    # ── Metadata ──
    props = doc.core_properties
    props.author = "Flavio Smirne"
    props.comments = ""

    # ── Save ──
    out_path = "./Resume.docx"
    doc.save(out_path)
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    build()
