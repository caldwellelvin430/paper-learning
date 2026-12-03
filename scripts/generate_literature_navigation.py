"""Generate research navigation from literature_catalog.yaml; never edit paper assets.

Requires Python 3.10+ and PyYAML. Run from any directory, with --check for read-only QA.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import re
import unicodedata
from urllib.parse import quote, unquote, urlsplit

import yaml

RESEARCH = "GeoAgent_Benchmark_Research"
CATALOG = f"{RESEARCH}/文献元数据/literature_catalog.yaml"
CSV_PATH = f"{RESEARCH}/文献元数据/literature_catalog.csv"
RESEARCH_CONFIG = f"{RESEARCH}/研究导航.yaml"
RESEARCH_HOME = f"{RESEARCH}/README.md"
READING_CENTER = "论文翻译/README.md"
FOCUS = f"{RESEARCH}/当前重点阅读.md"
METHODOLOGY = f"{RESEARCH}/科研方法论.md"
LITERATURE_INDEX = f"{RESEARCH}/文献总索引.md"
NORM = f"{RESEARCH}/文献分类与优先级规范.md"
HEADER = "<!-- 自动生成：仅修改 literature_catalog.yaml，再运行 scripts/generate_literature_navigation.py。 -->\n\n"
NAV_HEADER = "<!-- 自动生成。请在文献目录 literature_catalog.yaml 或研究导航.yaml 中维护内容。 -->\n\n"
REQUIRED = (
    "paper_id paper_title paper_short_name benchmark_name year publication source_url "
    "primary_category reading_priority priority_reason classification_reason research_value "
    "research_role secondary_tags measurement_target evaluation_mechanism ground_truth_type "
    "reproducibility feasibility_reason open_source_status resource_stages evidence_location "
    "verification_status reading_focus local_path chinese_primary english_primary "
    "translation_scope original_source_file review_scope record_path checked_on"
).split()


def cell(value):
    return str(value).replace("|", "&#124;").replace("\r", "").replace("\n", "<br>")


def table(headers, rows):
    return "| " + " | ".join(headers) + " |\n|" + "|".join("---" for _ in headers) + "|\n" + "".join(
        "| " + " | ".join(cell(x) for x in row) + " |\n" for row in rows
    ) + "\n"


def link(label, target, current):
    if urlsplit(str(target)).scheme in ("https", "http"):
        return f"[{cell(label)}]({target})"
    path, marker, fragment = target.partition("#")
    relative = os.path.relpath(path, str(Path(current).parent)).replace("\\", "/") if path else ""
    return f"[{cell(label)}]({quote(relative, safe='/._-')}{marker}{quote(fragment)})"


def sorted_papers(papers):
    return sorted(papers, key=lambda p: (p["reading_priority"], p["relevance_order"], p["paper_id"]))


def asset_links(paths, label, current):
    return " · ".join(link(label if len(paths) == 1 else f"{label}{i+1}", p, current) for i, p in enumerate(paths)) or "未归档独立入口"


def english(p, current):
    if not p['english_primary']:
        return link(p.get('source_label', '出版商原文'), p['source_url'], current)
    label = "本地摘要" if "仅摘要" in p["english_scope"] else "本地原文"
    return link(label, p["english_primary"], current) + " · " + link("官方", p["source_url"], current)


def chinese(p, current):
    if p.get("translation_available") is False:
        return p["translation_scope"]
    return (link(p['translation_scope'], p['chinese_primary'], current) if p['chinese_primary']
            else p['translation_scope'] + '（仅本地）')


def pdf(p, current):
    if p['pdf_paths']:
        return asset_links(p['pdf_paths'], 'PDF', current)
    if p.get('official_pdf_url'):
        return link('来源 PDF', p['official_pdf_url'], current)
    if p.get('publication_scope') == 'metadata_only':
        return '仅本地（见出版商原文）'
    return '本地原始 PDF 缺失（见官方原文）'


def reading_table(papers, current):
    return table(["论文", "年份", "中文译稿", "英文原文", "PDF", "精读笔记与阅读说明"], [
        [link(p["paper_title"], p["record_path"], current), p["year"], chinese(p, current),
         english(p, current), pdf(p, current), asset_links(p["reading_notes"], "阅读记录", current)]
        for p in sorted_papers(papers)
    ])


def methodology_nav(data, current):
    by_id = {p["paper_id"]: p for p in data["papers"]}
    text = ("# 科研方法论\n\n"
            "按研究方法检索文献。每篇的主类别、长期阅读优先级与资料入口见逐篇记录。\n\n")
    for name, ids in data.get("methodology", {}).items():
        text += f"## {name}\n\n"
        text += table(["论文", "研究用途"], [
            [link(p["paper_title"], p["record_path"], current), p["research_value"]]
            for p in (by_id[paper_id] for paper_id in ids)
        ])
    return text + link("返回科研导航", RESEARCH_HOME, current) + "\n"


def current_reading(papers, tasks):
    by_id = {p["paper_id"]: p for p in papers}
    rows = []
    for task in tasks:
        paper = by_id[task["paper_id"]]
        label = task.get("label", paper["paper_short_name"])
        rows.append([link(label, paper["record_path"], FOCUS), task["purpose"], task["extract"]])
    return ("# 当前重点阅读\n\n"
            "本阶段按规划、执行与能力编码的研究需要安排阅读。每篇记录可追溯到原文及归档资料。\n\n"
            + table(["论文", "阅读目的", "需要提取的信息"], rows)
            + "建议每条提取记录标明论文版本、章节或页码、任务证据和适用限制。\n\n"
            + link("返回科研导航", RESEARCH_HOME, FOCUS) + " · "
            + link("长期阅读优先级", f"{RESEARCH}/阅读优先级/README.md", FOCUS) + "\n")


def priority_nav(data, current):
    counts = collections.Counter(p["reading_priority"] for p in data["papers"])
    return table(["优先级", "数量", "阅读要求", "清单"], [
        [k, counts[k], v, link(k + " 阅读清单", f"{RESEARCH}/阅读优先级/{k}.md", current)]
        for k, v in data["priority_definitions"].items()
    ])


def build(data, research):
    papers, categories = data["papers"], data["categories"]
    cc = collections.Counter(p["primary_category"] for p in papers)
    pc = collections.Counter(p["reading_priority"] for p in papers)
    rc = collections.Counter(p["reproducibility"] for p in papers)
    by_category = collections.defaultdict(list)
    for paper in papers:
        by_category[paper["primary_category"]].append(paper)

    result = {}

    def emit(path, text, header=HEADER):
        result[path] = (header + text.rstrip() + "\n").encode("utf-8")

    def stats():
        return (f"共 **{len(papers)} 篇论文**，对应 {len(papers)} 个论文目录；分类与优先级统计由统一 YAML 自动生成。"
                f"最近核验：{data['checked_on']}。\n\n"
                + table(["统计项", "分布"], [["主类别", "；".join(f"{c['code']}：{cc[c['code']]}" for c in categories)],
                    ["阅读优先级", "；".join(f"{k}：{pc[k]}" for k in data["priority_definitions"])],
                    ["实证可行性（与阅读优先级独立）", "；".join(f"{k}：{rc[k]}" for k in data["feasibility_definitions"])]]))

    current = "README.md"
    navigation = [
        ("科研导航", RESEARCH_HOME, "研究问题、阶段成果与历史研究积累"),
        ("文献总索引", LITERATURE_INDEX, "全部论文的分类、阅读重点及逐篇记录"),
        ("论文阅读中心", READING_CENTER, "中文译稿、英文原文、PDF 与阅读笔记"),
        ("科研方法论", METHODOLOGY, "按方法专题查找文献"),
        ("当前重点阅读", FOCUS, "本阶段的阅读任务与证据提取要求"),
    ]
    text = ("# GeoBenchmark Research Library\n\n"
            "**地学智能体基准评测科研文献知识库**\n\n"
            + research["summary"].strip() + "\n\n"
            + f"文献 **{len(papers)} 篇** · 文献目录更新 **{data['checked_on']}**\n\n"
            + "## 研究与阅读入口\n\n"
            + table(["入口", "内容"], [[link(label, path, current), description] for label, path, description in navigation])
            + "## 文献分类\n\n"
            + table(["类别", "文献数", "收录范围"], [
                [link(c["code"] + "｜" + c["name"], f"{RESEARCH}/{c['directory']}/README.md", current),
                 cc[c["code"]], c["research_use"]] for c in categories
            ])
            + "## 仓库结构\n\n"
            "- " + link("GeoAgent_Benchmark_Research/", RESEARCH_HOME, current) + " — 科研导航、文献元数据和阶段成果。\n"
            "- " + link("论文翻译/", READING_CENTER, current) + " — 论文资料与阅读中心。\n"
            "- " + link("archive/", "archive/literature-batches/README.md", current) + " — 历史批次材料。\n"
            "- " + link("scripts/", "scripts", current) + " — 导航生成与校验。\n\n"
            + link("文献库维护说明", f"{RESEARCH}/分类维护说明.md", current) + "\n")
    emit(current, text, NAV_HEADER)

    current = RESEARCH_HOME
    text = ("# GeoBenchmark 科研导航\n\n"
            "## 当前研究方向\n\n" + research["summary"].strip() + "\n\n"
            "## 核心研究问题\n\n"
            + "\n".join("- " + question for question in research["questions"]) + "\n\n"
            "## 研究阶段与已有材料\n\n"
            + table(["进度", "内容", "资料"], [
                [stage["status"], stage["description"],
                 link(stage["label"], stage["path"], current) if "path" in stage else "—"]
                for stage in research["stages"]
            ])
            + "## 科研方法论\n\n"
            + link("按专题查阅方法论文", METHODOLOGY, current) + "。"
            + "专题包括" + "、".join(data.get("methodology", {})) + "。\n\n"
            "## 当前重点阅读\n\n"
            + link("本阶段阅读任务", FOCUS, current) + "列出逐篇阅读目的与提取项。"
            + link("长期阅读优先级", f"{RESEARCH}/阅读优先级/README.md", current) + "提供 P0–P3 清单。\n\n"
            "## 完整文献索引\n\n"
            + link("文献总索引", LITERATURE_INDEX, current) + " · "
            + link("论文阅读中心", READING_CENTER, current) + " · "
            + link("文献库维护说明", f"{RESEARCH}/分类维护说明.md", current) + "\n\n"
            "## 历史研究资料\n\n"
            "评价有效性、Ground Truth、评分器审计与实证复验资料作为历史研究积累和方法参考。\n\n"
            + "\n".join("- " + link(item["label"], item["path"], current) for item in research["history"]) + "\n")
    emit(current, text, NAV_HEADER)

    current = READING_CENTER
    text = ("# 论文阅读中心\n\n"
            f"按 A–G 主类别查阅全部 {len(papers)} 篇论文。展开类别可查看已归档资料；点论文标题进入逐篇记录，"
            "查阅图表、原页、核查报告及其他阅读材料。\n\n"
            + link("仓库首页", "README.md", current) + " · " + link("科研导航", RESEARCH_HOME, current) + "\n\n"
            "## 分类导航\n\n"
            + table(["类别", "论文数"], [
                [link(c["code"] + "｜" + c["name"], f"#{c['code'].lower()}", current), cc[c["code"]]]
                for c in categories
            ]))
    for c in categories:
        code, name = c["code"], c["name"]
        text += (f'<a name="{code.lower()}"></a>\n\n<details>\n<summary>{code}｜{name}（{cc[code]} 篇）</summary>\n\n'
                 + reading_table(by_category[code], current) + "</details>\n\n")
    text += link("Kim / Bhat 资料说明", "论文翻译/Kim_Bhat资料说明.md", current) + " · "
    text += link("GitHub 上传与克隆教程", "教学/GitHub上传与克隆教程.md", current) + "\n"
    emit(current, text, NAV_HEADER)

    emit(FOCUS, current_reading(papers, research["focus"]), NAV_HEADER)
    emit(METHODOLOGY, methodology_nav(data, METHODOLOGY))

    current = LITERATURE_INDEX
    text = ("# 文献总索引\n\n" + stats()
            + "每行进入包含原文证据、分类理由与重点章节的逐篇记录。\n\n"
            + link("科研方法论", METHODOLOGY, current) + " · "
            + link("论文阅读中心", READING_CENTER, current) + "\n\n")
    for c in categories:
        text += f"## {c['code']}｜{c['name']}\n\n" + table(
            ["论文 / 结构化记录", "实际 Benchmark", "年份 / 平台", "P", "R", "分类理由", "阅读重点", "原文证据", "资料目录"], [
                [link(p["paper_short_name"], p["record_path"], current), p["benchmark_name"], str(p["year"]) + " / " + p["publication"],
                 p["reading_priority"], p["reproducibility"], p["classification_reason"], p["reading_focus"], p["evidence_location"],
                 link("原论文目录", p["local_path"], current)] for p in sorted_papers(by_category[c["code"]])])
    emit(current, text)

    for c in categories:
        current = f"{RESEARCH}/{c['directory']}/README.md"
        text = (f"# {c['code']}｜{c['name']}\n\n共 {cc[c['code']]} 篇。{c['research_use']}。"
                "分类依据为 v1.0；兼有多项贡献的论文以研究用途确定唯一主类别，次要作用写入标签。\n\n"
                + table(["论文", "年份", "分类理由与研究价值", "重点阅读", "P / R"], [
                    [link(p["paper_short_name"], p["record_path"], current), p["year"],
                     p["classification_reason"] + "<br>" + p["research_value"], p["reading_focus"],
                     p["reading_priority"] + " / " + p["reproducibility"]] for p in sorted_papers(by_category[c["code"]])])
                + link("论文阅读中心", READING_CENTER + "#" + c["code"].lower(), current)
                + " · " + link("返回科研导航", RESEARCH_HOME, current) + "\n")
        emit(current, text)

    for priority, definition in data["priority_definitions"].items():
        current = f"{RESEARCH}/阅读优先级/{priority}.md"
        selected = [p for p in papers if p["reading_priority"] == priority]
        text = f"# {priority} 阅读清单\n\n{definition}。共 {len(selected)} 篇。阅读顺序不代表实验可行性排序。\n\n"
        text += table(["论文", "主类别", "优先级理由", "重点阅读章节", "实证可行性", "中文稿"], [
            [link(p["paper_short_name"], p["record_path"], current), p["primary_category"], p["priority_reason"],
             p["reading_focus"], p["reproducibility"], chinese(p, current)]
            for p in sorted(selected, key=lambda p: (p["primary_category"], p["relevance_order"]))])
        text += link("全部阅读优先级", f"{RESEARCH}/阅读优先级/README.md", current) + "\n"
        emit(current, text)
    current = f"{RESEARCH}/阅读优先级/README.md"
    emit(current, "# 阅读优先级\n\nP0–P3 衡量阅读必要性；实证可行性另用 R0/R1/R2/RU/N/A 管理。\n\n" + priority_nav(data, current))
    current = f"{RESEARCH}/02_核心文献阅读顺序.md"
    emit(current, "# 核心文献阅读顺序\n\n" + link("本阶段重点阅读与提取任务", FOCUS, current)
         + "。以下 P0–P3 清单用于长期查阅。\n\n" + priority_nav(data, current))
    current = f"{RESEARCH}/03_文献分类调整记录.md"
    baseline_size = data.get("baseline_collection_size", len(papers))
    new_papers = [p for p in papers if p.get("ingestion_batch")]
    emit(current, "# 文献分类核验与调整记录\n\n" + f"核验日期：{data['checked_on']}。\n\n"
         + f"保留原有 {baseline_size} 篇的 A–G 初始映射，没有更改已有文献主类别；当前另纳入 {len(new_papers)} 篇新文献。"
         "科研方法论作为 A–G 之外的专题导航，文献继续沿用唯一主类别。以下记录新增文献及已有条目的分类依据。\n\n"
         + table(["论文", "主类别", "核验后的定位依据"], [
             [link(p["paper_short_name"], p["record_path"], current), p["primary_category"], p["classification_reason"]]
             for p in papers if p.get("ingestion_batch") or p["paper_short_name"] in ["GeoContra", "GeoAnalystBench", "HTAM_EarthAgent", "GeoMMBench_GeoMMAgent", "AgentSuite", "AgentJudgeBench", "GeoAgent"]])
         + "未来调整须在 YAML 逐篇写入原类别、原文证据与调整理由，再重新生成导航；禁止仅凭标题改类。\n")

    current = f"{RESEARCH}/实证审计可行性/Benchmark可行性矩阵.md"
    text = ("# Benchmark 实证审计可行性矩阵\n\n" + f"核验日期：{data['checked_on']}。包括全部 {len(papers)} 篇，N/A 明确表示当前非独立审计对象。"
            "作者的公开声明、链接可访问、文件已下载及实际运行分别记录。论文/PDF在本地不计实验资产下载。\n\n"
            + table(["等级", "数量", "判定条件"], [[k, rc[k], v] for k, v in data["feasibility_definitions"].items()])
            + "## 逐篇判定\n\n" + table(["论文", "类别 / 阅读优先级", "可行性", "实际依据与未完成事项", "开源状态"], [
                [link(p["paper_short_name"], p["record_path"], current), p["primary_category"] + " / " + p["reading_priority"],
                 p["reproducibility"], p["feasibility_reason"], p["open_source_status"]]
                for p in sorted(papers, key=lambda p: (p["primary_category"], p["relevance_order"]))])
            + "## 分项与证据阶段\n\n每篇独立记录另列十项条件和五阶段资源状态。R1 是进一步做小规模验证的候选，不是已经复现；"
              "未核查的条件保留 RU/未核查。现阶段没有完成小规模真实评分/重放验证，不授予 R0。\n")
    emit(current, text)

    for p in papers:
        current = p["record_path"]
        text = f"# {p['paper_short_name']}：文献分类记录\n\n"
        fields = [("完整英文标题", p["paper_title"]), ("仓库短名称", p["paper_short_name"]), ("实际 Benchmark 名称", p["benchmark_name"]),
                  ("年份与平台", str(p["year"]) + "；" + p["publication"]), ("原文网址", link("官方原文", p["source_url"], current)),
                  ("唯一主类别", p["primary_category"]), ("阅读优先级", p["reading_priority"]), ("阅读优先级理由", p["priority_reason"]),
                  ("分类理由", p["classification_reason"]), ("研究用途", "；".join(p["research_role"]) + "：" + p["research_value"]),
                  ("辅助标签", "；".join(p["secondary_tags"])), ("主要测量对象", p["measurement_target"]),
                  ("评价机制", p["evaluation_mechanism"]), ("Ground Truth 类型", p["ground_truth_type"]),
                  ("实证审计可行性", p["reproducibility"]), ("可行性依据", p["feasibility_reason"]),
                  ("开源状态", p["open_source_status"]), ("原文证据位置", p["evidence_location"]),
                  ("核验状态", p["verification_status"]), ("原文核验范围", "；".join(p["review_scope"])),
                  ("重点阅读章节", p["reading_focus"]), ("局限与研究边界", p["limitations_note"]),
                  ("归档英文页数", p["english_document_pages"]), ("核验日期", p["checked_on"]),
                  ("实际目录", link(p["local_path"], p["local_path"], current))]
        if p.get("edition_note"): fields.append(("版本注意", p["edition_note"]))
        if p.get("publication_license"):
            fields.append(("转载许可与范围", p["publication_license"]))
        text += table(["字段", "核查记录"], fields)
        text += "## 阅读材料\n\n" + table(["材料", "入口 / 状态"], [
            ("中文主入口及范围", chinese(p, current)), ("其他中文稿及范围", " · ".join(link(m["scope"], m["path"], current) for m in p["chinese_materials"])),
            ("英文原文", english(p, current) + "；" + p["english_scope"]), ("PDF", pdf(p, current)),
            ("图表与原页", asset_links(p["figure_paths"], "图表/原页", current)), ("核查报告", asset_links(p["qa_paths"], "核查", current)),
            ("阅读说明", asset_links(p["reading_notes"], "阅读说明", current)),
            ("原文核验来源", link("原文入口", p["original_source_file"], current)) if p.get("publication_scope")
            else ("用于核验的本地原文", link("归档原文", p["original_source_file"], current)),
        ])
        used_paths = {p["chinese_primary"], p["english_primary"], p["original_source_file"],
                      *(m["path"] for m in p["chinese_materials"]), *p["pdf_paths"],
                      *p["figure_paths"], *p["qa_paths"], *p["reading_notes"]}
        extra_links = [link(item["label"], item["path"], current) for item in p["legacy_links"]
                       if item["path"] not in used_paths]
        if extra_links:
            text += "其他阅读材料 · " + " · ".join(extra_links) + "\n\n"
        text += "## 原文核验与研究判断\n\n"
        text += ("论文事实：标题、任务/Benchmark定位、测量对象、评价机制及 GT 摘要来自上列英文原文位置；"
                 "测量对象字段概括评价操作，不把局部得分外推为完整地学能力。\n\n"
                 "研究判断：分类理由、研究用途、阅读优先级与阅读问题依据 v1.0 和当前研究方向确定；"
                 "阅读问题用于后续核验，不表示已经发现评价缺陷。局限记录区分作者范围说明与本研究尚缺的证据。\n\n")
        if p["paper_short_name"] == "Beyond the Final Answer":
            text += "本地英文材料仅摘要；本次另从 PMLR 官方全文 PDF 阅读方法与实验，未把外部缓存写回原论文目录。\n\n"
        text += "## 实证条件分项检查\n\n" + table(["条件", "实际核查状态"], p["resource_check_items"].items())
        stage_names = {"author_claim": "1 作者声明", "link_provided": "2 提供链接", "accessible": "3 实际可访问", "downloaded": "4 文件已下载", "verified_run": "5 已验证运行"}
        text += "## 开源证据阶段\n\n" + table(["阶段", "状态"], [(stage_names[k], v) for k, v in p["resource_stages"].items()])
        text += "## 译稿范围声明摘录\n\n以下为现有中文稿开头，用于判断译稿范围，不用作英文研究结论的证据。\n\n```text\n" + p["translation_scope_evidence"].replace("```", "~~~") + "\n```\n\n"
        text += link("返回文献总索引", f"{RESEARCH}/文献总索引.md", current) + "\n"
        emit(current, text)

    output = io.StringIO(newline="")
    columns = list(dict.fromkeys(k for p in papers for k in p))
    topics = data.get("methodology", {})
    if topics:
        columns.append("methodology_topics")
    writer = csv.DictWriter(output, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    for p in papers:
        row = dict(p)
        if topics:
            row["methodology_topics"] = [name for name, ids in topics.items() if p["paper_id"] in ids]
        writer.writerow({k: json.dumps(v, ensure_ascii=False, separators=(",", ":")) if isinstance(v, (list, dict)) else str(v) for k, v in row.items()})
    result[CSV_PATH] = output.getvalue().encode("utf-8-sig")
    result[f"{RESEARCH}/01_文献总索引.csv"] = result[CSV_PATH]
    return result


def validate(root, data):
    errors = []
    papers = data["papers"]
    categories = {c["code"] for c in data["categories"]}
    if categories != set("ABCDEFG"): errors.append("主类别必须严格为 A–G")
    for key in ("paper_id", "paper_short_name", "local_path", "record_path", "paper_title"):
        values = ["".join(c for c in unicodedata.normalize("NFKC", str(p[key])).casefold() if c.isalnum()) for p in papers]
        if len(values) != len(set(values)): errors.append("重复唯一键：" + key)
    identifiers = {}
    for p in papers:
        url = p["source_url"]
        match = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", url, re.I)
        doi = re.search(r"doi\.org/(10\.[^?#]+)", url, re.I)
        identifier = "arxiv:" + match[1] if match else (doi[1].lower().rstrip("/.") if doi else None)
        if identifier and identifier in identifiers: errors.append("重复论文标识：" + identifier)
        elif identifier: identifiers[identifier] = p["paper_id"]
    paper_ids = {p["paper_id"] for p in papers}
    for topic, ids in data.get("methodology", {}).items():
        if len(ids) != len(set(ids)) or set(ids) - paper_ids:
            errors.append(f"专题引用重复或不存在：{topic}")
    actual = {p.name for p in (root / "论文翻译").iterdir() if p.is_dir()}
    indexed = {Path(p["local_path"]).name for p in papers}
    if actual != indexed: errors.append(f"论文目录不一致：未纳入 {actual-indexed}，失效目录 {indexed-actual}")
    for p in papers:
        scope = p.get("publication_scope")
        restricted_derivatives = scope in ("metadata_only", "unmodified_pdf")
        for k in REQUIRED:
            if restricted_derivatives and k in ("chinese_primary", "english_primary"):
                continue
            if k not in p or p[k] in (None, "", []): errors.append(f"{p['paper_id']} 缺失 {k}")
        if restricted_derivatives and any(p[k] for k in (
            "chinese_primary", "english_primary", "chinese_materials", "english_materials", "figure_paths"
        )):
            errors.append(f"{p['paper_id']} 译稿、提取原文及图表仅可本地归档")
        if scope == "metadata_only" and p["pdf_paths"]:
            errors.append(f"{p['paper_id']} 仅可发布书目与原文链接")
        if scope == "unmodified_pdf" and not p["pdf_paths"]:
            errors.append(f"{p['paper_id']} 缺少获准分享的原始 PDF")
        if p["primary_category"] not in categories: errors.append(f"{p['paper_id']} 主类别非法")
        if p["reading_priority"] not in data["priority_definitions"]: errors.append(f"{p['paper_id']} 优先级非法")
        if p["reproducibility"] not in data["feasibility_definitions"]: errors.append(f"{p['paper_id']} 可行性非法")
        expected_record = f"{RESEARCH}/文献元数据/逐篇/{p['paper_short_name']}.md"
        if p["record_path"] != expected_record or "/" in p["paper_short_name"] or "\\" in p["paper_short_name"]:
            errors.append(f"{p['paper_id']} 独立记录输出路径非法")
        paths = [p[k] for k in ("local_path", "chinese_primary", "english_primary", "original_source_file")]
        paths += [m["path"] for m in p["chinese_materials"]] + [a["path"] for a in p["legacy_links"]]
        for k in ("pdf_paths", "english_materials", "figure_paths", "qa_paths", "reading_notes"): paths += p[k]
        for path in paths:
            if not path or (path == p["source_url"] and restricted_derivatives):
                continue
            resolved = (root / path).resolve()
            if not resolved.is_relative_to(root): errors.append("资料路径越出仓库：" + path)
            elif not resolved.exists(): errors.append("资料不存在：" + path)
        if len(p["resource_check_items"]) != 10: errors.append(f"{p['paper_id']} 实证分项不是10项")
        if len(p["resource_stages"]) != 5: errors.append(f"{p['paper_id']} 开源阶段不是5项")
    if hashlib.sha256((root / data["norm_path"]).read_bytes()).hexdigest() != data["norm_sha256"]:
        errors.append("原始规范哈希不一致")
    return errors


def validate_research(research, data):
    def filled(mapping, keys):
        return isinstance(mapping, dict) and all(
            isinstance(mapping.get(key), str) and mapping[key].strip() for key in keys
        )

    if not filled(research, ("summary",)):
        return [f"{RESEARCH_CONFIG} 缺少研究定位"]
    errors = []
    questions = research.get("questions")
    if not isinstance(questions, list) or not questions or not all(isinstance(q, str) and q.strip() for q in questions):
        errors.append("核心研究问题须为非空文本列表")
    for group, fields in (("stages", ("status", "description")), ("history", ("label", "path")),
                          ("focus", ("paper_id", "purpose", "extract"))):
        items = research.get(group)
        if not isinstance(items, list) or not items or not all(filled(item, fields) for item in items):
            errors.append(f"{RESEARCH_CONFIG} 的 {group} 缺少必填内容")
    if errors:
        return errors
    for stage in research["stages"]:
        if ("path" in stage or "label" in stage) and not filled(stage, ("label", "path")):
            errors.append("研究阶段的资料入口须填写名称和路径")
    ids = [task["paper_id"] for task in research["focus"]]
    if len(ids) != len(set(ids)):
        errors.append("当前重点阅读包含重复的 paper_id")
    missing = sorted(set(ids) - {paper["paper_id"] for paper in data["papers"]})
    if missing:
        errors.append("当前重点阅读引用不存在的 paper_id：" + "、".join(missing))
    if any("label" in task and not filled(task, ("label",)) for task in research["focus"]):
        errors.append("当前重点阅读的显示名称须为非空文本")
    return errors


def check_links(root, files):
    errors, total = [], 0
    for rel, content in files.items():
        if not rel.endswith(".md"): continue
        text = re.sub(r"```.*?```", "", content.decode("utf-8"), flags=re.S)
        for target in re.findall(r"\]\(([^\n)]+)\)", text):
            target = target.strip("<>")
            parts = urlsplit(target)
            if parts.scheme or parts.netloc: continue
            total += 1
            resolved = ((root / rel).parent.joinpath(unquote(parts.path)) if parts.path else root / rel).resolve()
            if not resolved.is_relative_to(root):
                errors.append(f"{rel}：链接越界 {target}")
                continue
            path = resolved.relative_to(root).as_posix()
            if not resolved.exists() and path not in files:
                errors.append(f"{rel}：链接不存在 {target}")
                continue
            if parts.fragment and path == READING_CENTER:
                content = files[path] if path in files else resolved.read_bytes()
                anchor = f'<a name="{unquote(parts.fragment)}"></a>'
                if anchor not in content.decode("utf-8"):
                    errors.append(f"{rel}：阅读分类锚点不存在 {target}")
    return errors, total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true", help="read-only: check metadata, generated content and links")
    args = parser.parse_args()
    root = args.root.resolve()
    data = yaml.safe_load((root / CATALOG).read_text(encoding="utf-8-sig"))
    research = yaml.safe_load((root / RESEARCH_CONFIG).read_text(encoding="utf-8-sig"))
    errors = validate(root, data) + validate_research(research, data)
    if errors:
        raise SystemExit("\n".join(errors))
    generated = build(data, research)
    for rel in generated:
        if not (root / rel).resolve().is_relative_to(root):
            raise SystemExit("生成文件路径越出仓库：" + rel)
    errors, links = check_links(root, generated)
    if errors: raise SystemExit("\n".join(errors))
    changed = [rel for rel, content in generated.items() if not (root / rel).exists() or (root / rel).read_bytes() != content]
    if args.check and changed:
        raise SystemExit("生成内容未同步：\n" + "\n".join(changed))
    if not args.check:
        for rel in changed:
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(generated[rel])
    print(json.dumps({"mode": "check" if args.check else "generate", "papers": len(data["papers"]),
                      "generated_files": len(generated), "changed_files": len(changed), "local_links_checked": links,
                      "categories": dict(collections.Counter(p["primary_category"] for p in data["papers"])),
                      "priorities": dict(collections.Counter(p["reading_priority"] for p in data["papers"]))}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
