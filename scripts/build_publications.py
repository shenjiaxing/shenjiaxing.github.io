#!/usr/bin/env python3
"""
Generate _data/publications.yml from pub_journal.bib, pub_conference.bib, and pub_other.bib.
Run this script whenever you update any .bib file:
    python3 scripts/build_publications.py
"""

import html
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

VENUE_SHORT_MAP = [
    ("International Conference on Machine Learning", "ICML"),
    ("SIGKDD", "KDD"),
    ("The Web Conference", "WWW"),
    ("World Wide Web Conference", "WWW"),
    ("Empirical Methods in Natural Language Processing", "Findings of EMNLP"),
    ("ACL-IJCNLP", "Findings of ACL"),
    ("AAAI Conference", "AAAI"),
    ("INFOCOM", "IEEE INFOCOM"),
    ("Network Protocols (ICNP)", "IEEE ICNP"),
    ("Quality of Service (IWQoS)", "IEEE/ACM IWQoS"),
    ("Information and Knowledge Management (CIKM)", "ACM CIKM"),
    ("Data Mining (ICDM)", "IEEE ICDM"),
    ("Data Engineering (ICDE", "IEEE ICDE"),
    ("Computational Linguistics (COLING)", "COLING"),
    ("Data Mining and Applications (ADMA)", "ADMA"),
    ("Behavioural and Social Computing (BESC)", "BESC"),
    ("APWeb", "APWeb–WAIM"),
    ("Sensing, Communication, and Networking (SECON)", "IEEE SECON"),
    ("Parallel and Distributed Systems (ICPADS)", "IEEE ICPADS"),
    ("Parallel Processing (ICA3PP)", "ICA3PP"),
    ("UIC-ATC-ScalCom", "IEEE UIC"),
    ("Transactions on Information Systems", "ACM TOIS"),
    ("Transactions on Autonomous and Adaptive Systems", "ACM TAAS"),
    ("Interactive, Mobile, Wearable and Ubiquitous Technologies", "ACM IMWUT"),
    ("Transactions on Networking", "IEEE TON"),
    ("Transactions on Mobile Computing", "IEEE TMC"),
    ("Transactions on Knowledge and Data Engineering", "IEEE TKDE"),
    ("Transactions on Computers", "IEEE TC"),
    ("Transactions on Multimedia", "IEEE TMM"),
    ("Transactions on Parallel and Distributed Systems", "IEEE TPDS"),
    ("Transactions on Neural Networks and Learning Systems", "IEEE TNNLS"),
    ("Transactions on Circuits and Systems for Video Technology", "IEEE TCSVT"),
    ("Transactions on Cognitive Communications and Networking", "IEEE TCCN"),
    ("Transactions on Emerging Topics in Computational Intelligence", "IEEE TETCI"),
    ("Transactions on Computational Imaging", "IEEE TCI"),
    ("Selected Areas in Communications", "IEEE JSAC"),
    ("Internet of Things Journal", "IEEE IoTJ"),
    ("IEEE Network", "IEEE Network"),
    ("International Journal of Computer Vision", "IJCV"),
    ("Medical Image Analysis", "MedIA"),
    ("CCF Transactions on Pervasive Computing", "CCF TPCI"),
    ("Applied Soft Computing", "ASOC"),
    ("Engineering Applications of Artificial Intelligence", "EAAI"),
    ("Future Generation Computer Systems", "FGCS"),
    ("Computers and Electronics in Agriculture", "COMPAG"),
    ("Big Data Mining and Analytics", "BDMA"),
    ("High-Confidence Computing", "HCC"),
    ("GeoInformatica", "GeoInformatica"),
    ("Frontiers of Computer Science", "FCS"),
    ("Personal and Ubiquitous Computing", "PUC"),
    ("World Wide Web", "WWWJ"),
    ("Drones", "Drones"),
    ("Computers, Materials", "CMC"),
]


def clean_latex(text: str) -> str:
    if not text:
        return ""
    s = re.sub(r"\s+", " ", text).strip()
    s = s.replace("\\&", "&").replace("\\%", "%").replace("\\_", "_")
    s = s.replace("---", "—").replace("--", "–")
    # Remove protective braces while keeping content
    s = s.replace("{", "").replace("}", "")
    return s.strip()


def format_single_author(raw: str) -> str:
    a = clean_latex(raw)
    if not a:
        return ""
    if "," in a:
        parts = [p.strip() for p in a.split(",", 1)]
        last, first = parts[0], parts[1]
        # Move trailing asterisk from last name to end of full name
        star = ""
        if last.endswith("*"):
            last = last[:-1].strip()
            star = "*"
        elif first.endswith("*"):
            first = first[:-1].strip()
            star = "*"
        return f"{first} {last}{star}".strip()
    return a


def format_authors(raw_authors: str):
    if not raw_authors:
        return "", ""
    parts = [p.strip() for p in re.split(r"\s+and\s+", raw_authors) if p.strip()]
    formatted = [format_single_author(p) for p in parts]
    plain = ", ".join(formatted)
    html_parts = []
    for name in formatted:
        escaped = html.escape(name)
        if re.search(r"\bJiaxing\s+Shen\b|\bShen\s+Jiaxing\b", name, re.I):
            html_parts.append(f"<strong>{escaped}</strong>")
        else:
            html_parts.append(escaped)
    return plain, ", ".join(html_parts)


def get_venue_short(venue: str, category: str) -> str:
    for needle, short in VENUE_SHORT_MAP:
        if needle.lower() in venue.lower():
            return short
    m = re.search(r"\(([A-Za-z0-9/\-–\s]{2,14})\)", venue)
    if m:
        return m.group(1).strip()
    if category == "other":
        return "Book / Thesis"
    return venue[:28] + ("…" if len(venue) > 28 else "")


def normalize_doi(raw_doi: str) -> str:
    if not raw_doi:
        return ""
    d = clean_latex(raw_doi)
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d, flags=re.I).strip()
    return d


def build_clean_bibtex(etype: str, key: str, fields: dict) -> str:
    bib_type = "inproceedings" if etype == "proceedings" else etype
    keep_order = ["title", "author", "journal", "booktitle", "year", "volume", "number", "pages", "publisher", "doi", "url"]
    lines = [f"@{bib_type}{{{key},"]
    for k in keep_order:
        val = fields.get(k, "").strip()
        if not val:
            continue
        if k == "doi":
            val = normalize_doi(val)
        elif k == "author":
            val = re.sub(r"\*", "", val)
            val = re.sub(r"\s+,", ",", val)
            val = re.sub(r"\s{2,}", " ", val).strip()
        if bib_type == "inproceedings" and k == "journal":
            lines.append(f"  booktitle = {{{val}}},")
        else:
            lines.append(f"  {k} = {{{val}}},")
    lines.append("}")
    return "\n".join(lines)


def parse_bib(path: Path, category: str):
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.M)
    matches = list(pattern.finditer(text))
    entries = []
    for idx, m in enumerate(matches):
        etype = m.group(1).lower()
        key = m.group(2).strip()
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end]

        fields = {}
        fpat = re.compile(
            r'(\w+)\s*=\s*(?:\{((?:[^{}]|\{[^{}]*\})*)\}|"([^"]*)"|([A-Za-z0-9_\-]+))',
            re.S,
        )
        for fm in fpat.finditer(body):
            k = fm.group(1).lower()
            v = fm.group(2) if fm.group(2) is not None else (fm.group(3) if fm.group(3) is not None else fm.group(4))
            fields[k] = re.sub(r"\s+", " ", v).strip()

        title = clean_latex(fields.get("title", ""))
        venue = clean_latex(fields.get("journal") or fields.get("booktitle") or "")
        year_raw = clean_latex(fields.get("year", ""))
        year_num = int(year_raw) if year_raw.isdigit() else 0
        authors_plain, authors_html = format_authors(fields.get("author", ""))

        ccf = re.sub(r"[-\s]+", " ", clean_latex(fields.get("ccf", ""))).upper()
        if ccf == "CCF A":
            ccf = "CCF-A"
        elif ccf == "CCF B":
            ccf = "CCF-B"
        else:
            ccf = ""

        jcr = re.sub(r"[-\s]+", " ", clean_latex(fields.get("jcr", ""))).upper()
        jcr = "JCR-Q1" if jcr == "JCR Q1" else ""

        award = clean_latex(fields.get("note", ""))
        if award not in ("Best Paper Award", "Best Student Paper Runner-up", "IEEE Best Workshop Paper"):
            award = ""

        doi = normalize_doi(fields.get("doi", ""))
        url = clean_latex(fields.get("url", ""))
        if not url and doi:
            url = f"https://doi.org/{doi}"

        localpdf_raw = clean_latex(fields.get("localpdf", ""))
        pdf_url = ""
        if localpdf_raw:
            candidate = ROOT / "pdf" / f"{localpdf_raw}.pdf"
            if candidate.exists():
                pdf_url = f"/pdf/{localpdf_raw}.pdf"

        if ccf == "CCF-A":
            priority = 0
        elif ccf == "CCF-B":
            priority = 1
        elif jcr == "JCR-Q1":
            priority = 2
        else:
            priority = 3

        # Give award papers a slight boost within same year
        if award:
            priority = min(priority, 0) - 0.5

        safe_id = re.sub(r"[^a-zA-Z0-9_-]", "-", key)
        entries.append(
            {
                "id": f"pub-{safe_id}",
                "key": key,
                "category": category,
                "title": title,
                "authors": authors_plain,
                "authors_html": authors_html,
                "venue": venue,
                "venue_short": get_venue_short(venue, category),
                "year": year_num,
                "year_group": "2019 and Before" if (year_num and year_num <= 2019) else (str(year_num) if year_num else "Other"),
                "ccf": ccf,
                "jcr": jcr,
                "award": award,
                "doi": doi,
                "url": url,
                "pdf": pdf_url,
                "priority": priority,
                "source_order": idx,
                "bibtex": build_clean_bibtex(etype, key, fields),
            }
        )
    return entries


def main():
    all_entries = []
    all_entries.extend(parse_bib(ROOT / "pub_journal.bib", "journal"))
    all_entries.extend(parse_bib(ROOT / "pub_conference.bib", "conference"))
    all_entries.extend(parse_bib(ROOT / "pub_other.bib", "other"))

    # Group by year_group
    groups_map = {}
    for item in all_entries:
        yg = item["year_group"]
        groups_map.setdefault(yg, []).append(item)

    def group_sort_key(yg):
        if yg == "Other":
            return -1
        if yg == "2019 and Before":
            return 2019
        return int(yg) if yg.isdigit() else 0

    groups = []
    for yg in sorted(groups_map.keys(), key=group_sort_key, reverse=True):
        items = groups_map[yg]
        if yg == "2019 and Before":
            items.sort(key=lambda x: (-x["year"], x["priority"], x["source_order"]))
        else:
            items.sort(key=lambda x: (x["priority"], x["source_order"]))
        slug = "2019-and-before" if yg == "2019 and Before" else yg.lower()
        groups.append({"label": yg, "slug": slug, "items": items})

    counts = {
        "total": len(all_entries),
        "journal": sum(1 for x in all_entries if x["category"] == "journal"),
        "conference": sum(1 for x in all_entries if x["category"] == "conference"),
        "other": sum(1 for x in all_entries if x["category"] == "other"),
        "ccfa": sum(1 for x in all_entries if x["ccf"] == "CCF-A"),
        "awards": sum(1 for x in all_entries if x["award"]),
    }

    payload = {"counts": counts, "groups": groups}
    out_path = ROOT / "_data" / "publications.json"
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} ({counts})")


if __name__ == "__main__":
    main()
