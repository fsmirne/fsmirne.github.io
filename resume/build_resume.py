"""Build Resume.docx — the public resume served as Resume.pdf on fsmirne.github.io.

Positioning: senior engineering director who is still a hands-on architect — org leadership
(managing managers, budget, roadmap) paired with personally-written reference implementations,
canonical data models, and LLM-assisted engineering. Self-contained: owns all styling helpers.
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
        section.top_margin = Cm(1.5)
        section.bottom_margin = Cm(1.5)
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
    run = p_title.add_run("Senior Director of Engineering  ·  Data & Platform Architect")
    set_run_font(run, 11, bold=True, small_caps=True, color=COLOR_DARK_GRAY)

    p_contact = doc.add_paragraph()
    p_contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(p_contact, after=4)
    run = p_contact.add_run("Orlando Metropolitan Area, FL  |  flavio@smirne.com  |  linkedin.com/in/smirne")
    set_run_font(run, 10, color=COLOR_DARK_GRAY)

    # ═══════════════════════════════════════════
    # 2. PROFESSIONAL SUMMARY
    # ═══════════════════════════════════════════
    add_section_heading(doc, "Professional Summary")

    p = doc.add_paragraph()
    set_paragraph_spacing(p, after=2)
    summary = (
        "Senior engineering leader and hands-on architect with 20+ years building data platforms, real-time decisioning systems, and large-scale analytics architectures across retail, financial services, e-commerce, and insurance. "
        "Currently leads a 40-person engineering organization at Appriss Retail — owning hiring, talent development, budget, and the multi-year platform roadmap — while remaining its most senior technical contributor: author of the canonical enterprise data model underpinning ~40% of U.S. omnichannel transactions, writer of its reference implementation, and builder of LLM-powered tooling that cut client onboarding time by 40%. "
        "Pairs executive-level ownership of strategy and budget with the ability to personally design, prototype, and prove the systems the organization builds."
    )
    run = p.add_run(summary)
    set_run_font(run, 10)

    # ═══════════════════════════════════════════
    # 3. CORE EXPERTISE
    # ═══════════════════════════════════════════
    add_section_heading(doc, "Core Expertise")

    for label, items in [
        ("Leadership & Strategy", [
            "Engineering Org Leadership (Managing Managers)", "Hiring & Talent Development",
            "Budget & Roadmap Ownership", "Executive (C-Level) Partnership", "Vendor & Technology Evaluation",
        ]),
        ("Architecture", [
            "Enterprise Data Architecture", "Solution & Integration Architecture", "Event-Driven & API Architecture",
            "Data Modeling & Information Architecture", "Platform Modernization & Re-Platforming",
        ]),
        ("Data & Platforms", [
            "Snowflake", "dbt", "GCP BigQuery", "Azure Data Platforms", "PostgreSQL", "SQL Server",
            "ETL/ELT Pipeline Design", "Data Governance & Quality Frameworks", "Self-Service Analytics",
        ]),
        ("AI/ML & Decisioning", [
            "AI/ML Enablement (LLMs, traditional ML)", "LLM-Assisted Engineering", "Real-Time Decisioning & Scoring",
            "Fraud & Risk Platforms", "AML/KYC",
        ]),
        ("Languages & Tools", [
            "Python", "C#/.NET", "SQL", "JavaScript", "REST APIs", "Tableau / Power BI / Splunk",
        ]),
    ]:
        add_skill_group(doc, label, items)

    # ═══════════════════════════════════════════
    # 4. WORK EXPERIENCE
    # ═══════════════════════════════════════════
    add_section_heading(doc, "Work Experience")

    # ── Appriss Retail ──
    add_job_header(doc, "Senior Director of Implementation", "Appriss Retail", "12/2024 – Present", "Irvine, CA (Remote)")
    for b in [
        "Lead a 40-person engineering organization through 8 direct reports — 4 software engineering managers, a QA manager, a Director of Data Engineering, a product owner, and a scrum master — owning hiring, talent development, the department budget, and the multi-year platform roadmap.",
        "Own the enterprise technical architecture and data strategy across the full product portfolio: POS and e-commerce data spanning over $1 trillion in annual transactions and ~250M unique customer identifiers, representing ~40% of U.S. omnichannel transactions across 60+ of the top 100 U.S. retailers.",
        "Architected the Appriss Retail Data Model v3, the canonical enterprise data model serving as the single foundation for analytics, fraud detection, and AI/ML return-authorization decisioning across every product — and established the data standards and governance frameworks that keep it consistent across all client integrations.",
        "Personally wrote the first POS and e-commerce parsers on ARDM v3 as a working proof-of-concept, validated against a live client — establishing the reference implementation that anchors the new ingestion model and sets the technical bar for the organization.",
        "Leading the re-architecture of the enterprise ingestion platform from Azure/Python pipelines feeding a Greenplum MPP cluster to a Snowflake/dbt ELT ecosystem — separating storage from compute to eliminate contention between ingestion and analytics workloads and scale elastically across all clients.",
        "Built an LLM-backed data discovery tool that auto-generates schema analysis of raw client data and produces a working conversion prototype mapping it to ARDM v3 — cutting client implementation timelines by 40%.",
    ]:
        add_bullet(doc, b)

    # ── GameStop ──
    add_job_header(doc, "Director, E-Commerce Fraud", "GameStop", "03/2022 – 12/2024", "Grapevine, TX (Remote)")
    for b in [
        "Owned the e-commerce fraud function end to end — strategy, technology, operations, and the department budget — leading the organization through two fraud managers and reporting performance directly to the CFO, CISO, and CTO.",
        "Re-architected the global fraud platform around an ML-first real-time decisioning model, relegating the legacy rules engine to a thin policy layer and reducing the fraud rate by 68% through ML-driven detection, real-time scoring, and data-driven policy optimization.",
        "Architected the fraud analytics and reporting platform on GCP BigQuery, Amazon S3, and REST integrations, enabling data-driven decisioning across fraud, finance, and executive leadership.",
        "Personally wrote much of the team's .NET tooling — including a bulk fraud-resolution client integrated with Accertify and the GameStop Dispute Management System, which produced every fraud and chargeback report delivered to the C-suite.",
        "Built and automated the global chargeback mitigation and dispute-response programs, transforming a reactive process into a proactive, analytics-driven pipeline covering account takeover, card testing, AML, and transaction fraud.",
    ]:
        add_bullet(doc, b)

    # ── Accertify ──
    add_job_header(doc, "Solution Productization Architect", "Accertify (American Express)", "01/2014 – 03/2022", "Itasca, IL")
    for b in [
        "Designed the airline data model from the ground up — the foundational schema behind fraud systems serving 8 of the 10 largest global airlines (United, Delta, Southwest, Air France-KLM) — and defined the retail and ticketing vertical models deployed to every Accertify client globally as the basis for fraud detection, analytics, and reporting.",
        "Architected platforms that sustained peak loads of 50M+ transactions and over $6B in processed volume on a single Black Friday, delivering highly available enterprise fraud systems with zero downtime across engineering, data science, product, and client services.",
        "Re-engineered core fraud detection algorithms, materially improving accuracy and reducing false positives.",
        "Architected self-service analytics platforms that became a key differentiator in client retention and new-business acquisition.",
        "Recipient of the American Express President's Award for top 1% global performance.",
    ]:
        add_bullet(doc, b)

    # ── State Farm ──
    add_job_header(doc, "Lead Developer, Data & Mobile Platforms", "State Farm Insurance", "04/2008 – 01/2014", "Bloomington, IL")
    for b in [
        "Designed the data aggregation system that served as the central orchestrator for all data requests across mobile and web applications — a unified API layer consolidating data services from disparate enterprise backends.",
        "Led development of State Farm Pocket Agent for Windows Phone, one of the industry's earliest mobile insurance applications.",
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
        "Managed the Import/Export team, owning every data format supported in Mathematica — dozens of file formats across data ingestion and export.",
        "Personally wrote many of the file importers and authored the Rasterize function that converts Mathematica expressions into raster images — still core to the product today.",
    ]:
        add_bullet(doc, b)

    # ═══════════════════════════════════════════
    # 5. EDUCATION
    # ═══════════════════════════════════════════
    add_section_heading(doc, "Education")

    for degree, school, year, note in [
        ("Bachelor of Science, Computer Engineering", "University of Illinois, Champaign-Urbana", "2003", "Dean's List"),
        ("Bachelor of Science, Civil Engineering", "University of São Paulo, São Carlos, SP, Brazil", "1999", ""),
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
