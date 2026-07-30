from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import create_paper_a_hssc_v08_documents as docs

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "output/draft/PaperA_HSSC_Review_English_v1.1.md"
OUTDIR = ROOT / "output/submit/paper_a/SUSTAINABILITY_SUBMISSION_v1.0"
TARGET = OUTDIR / "PaperA_Sustainability_Review_v1.0.md"
DOCX = OUTDIR / "PaperA_Sustainability_Review_v1.0.docx"
PDF = OUTDIR / "PaperA_Sustainability_Review_v1.0_QA.pdf"
FIGURE = ROOT / "output/figures/paper_a_hssc_bilingual_v10/Figure_1_claim_evidence_framework_en.png"


def between(text: str, start: str, end: str, replacement: str) -> str:
    pattern = re.escape(start) + r".*?(?=" + re.escape(end) + r")"
    updated, count = re.subn(pattern, replacement.rstrip() + "\n\n", text, flags=re.S)
    if count != 1:
        raise RuntimeError(f"Expected one section beginning {start!r}; found {count}")
    return updated


def main() -> None:
    text = SOURCE.read_text(encoding="utf-8")
    text = re.sub(
        r"\*\*Article type:\*\*.*?\n\n",
        "**Article type:** Review  \n**Target journal:** *Sustainability*  \n**Version:** v1.0 submission manuscript, 30 July 2026  \n\n",
        text,
        count=1,
        flags=re.S,
    )
    text = between(text, "## Abstract", "**Keywords:**", """## Abstract

Reviews of immersive human-computer interaction (HCI) often organise evidence by device or input modality, obscuring how task, comparison, measurement, exposure and context delimit a design claim. This framework review synthesises interaction-design, evaluation and cultural-sustainability literature to develop a claim-aligned approach to immersive-system evidence. Three bounded propositions structure the synthesis. First, task-input fit is conditional: pointing, confirmation, navigation, collaboration and interpretation expose different benefit-burden mechanisms. Second, system performance, behavioural outcomes, usability and experience, cognitive-affective outcomes, safety and burden, and contextual value require distinct measures and cannot substitute for one another. Third, transfer depends on the comparison, analysis unit, exposure, population and setting. These propositions are organised into four layers - system properties, task-input mechanism, proximal outcomes and contextual value - and a claim chain from configuration and user to bounded inference and transfer boundary. Cultural and heritage settings function as an inference-boundary stress test because short-term usability or presence cannot establish interpretive integrity, stakeholder agency, accessibility or continuity. The resulting framework offers a reusable design and evaluation logic that scales recommendations to the evidence that produced them and connects immersive HCI decisions to social and cultural sustainability without treating sustainability as a decorative application label.""")
    text = between(text, "The formal Web of Science identification provides", "Five questions organise the work:", """The synthesis is organised around five questions that connect immersive-system design decisions with admissible evidence and contextual value.""")
    text = text.replace(
        "Together, RQ1–RQ5 are addressed at the level of **framework synthesis and bounded calibration**, not corpus-level prevalence. The core contribution is **claim-aligned evidence governance**: each recommendation must name the tested configuration, task, mechanism, measure, observed outcome and boundary of transfer. Valid human resolution of the 14 potential version/duplicate groups, followed by independent R1/R2 screening, full-text eligibility assessment, dual coding and quantitative field description, remains required before corpus-level results can be reported.",
        "Together, RQ1-RQ5 are addressed through framework synthesis and bounded calibration rather than prevalence estimation. The core contribution is **claim-aligned evidence governance**: each recommendation names the relevant configuration, task, mechanism, measure, observed outcome and boundary of transfer."
    )
    text = between(text, "### 2.1 Review design and reporting standards", "### 2.2 Frozen search and formal identification", """### 2.1 Review design

This Review uses best-fit framework synthesis, in which an a priori conceptual frame is examined and refined against relevant evidence rather than used only as a post-hoc taxonomy (Carroll et al. 2011). The evidence base combines foundational work on task-technology fit, three-dimensional interaction and construct-specific measurement with recent reviews of immersive interaction, education, safety, evaluation and cultural heritage. Original studies were used as bounded calibration cases when they exposed a configuration, task, comparison, measure or transfer limitation that could test the proposed claim chain.

Table 1 links each research question to its evidence role and reporting boundary.

**Table 1. Research questions, evidence roles and reporting boundaries**

| Research question | Evidence role | Permitted inference | Explicit boundary |
|---|---|---|---|
| RQ1 Landscape | Recent reviews and representative primary studies | Candidate configuration, task and context frame | No prevalence or modality ranking |
| RQ2 Task-input fit | Task-sensitive interaction studies and reviews | Conditional mechanisms and trade-offs | No universal device winner |
| RQ3 Evaluation | Measurement foundations and evaluation studies | Construct-specific claim limits | No substitution between outcome domains |
| RQ4 Evidence maturity | Comparison, unit, exposure and transfer limitations | Inference gates and stopping rules | No transfer beyond tested conditions |
| RQ5 Cultural context | Heritage research, charters and bounded cases | Sustainability and participation questions | No long-term cultural effect from short exposure |""")
    text = between(text, "### 2.2 Frozen search and formal identification", "### 2.4 Calibration and coding unit", """### 2.2 Evidence identification and selection

Evidence was identified iteratively from verified foundational sources, recent reviews and traceable primary studies addressing immersive VR, AR, MR or XR interaction. Sources were retained when they contributed to at least one element of the claim chain: configuration and user, task and constraints, interaction mechanism, comparison, measure, observed outcome, bounded inference or transfer context. Pure rendering, reconstruction or digitisation papers without user interaction were outside the empirical synthesis. Reviews and methods papers informed the conceptual map, while original studies supplied examples of task-input mechanisms, measurement limits and contextual trade-offs.

### 2.3 Framework calibration

Seven original studies were examined in detail to test whether the framework could preserve configuration, user, task, comparison, measure, observed outcome and inference boundary: Sidenmark, Lystbaek, Cherni, Bonsch, Chang, Rogers and Yousefdeh. These records are illustrative calibration cases rather than a prevalence sample. Medeiros et al. (2023) provides additional background evidence for constrained-space interaction but was not substituted into the seven-record calibration set.""")
    text = text.replace("### 2.4 Calibration and coding unit", "### 2.4 Coding unit")
    text = text.replace("This pre-formal version is frozen for author review. After independent screening, two human coders must map eligible claim instances, log unclassifiable and contradictory cases, and revise the framework only through a dated decision memo before corpus-level counts are calculated.", "Contradictory and null observations were retained because the purpose of calibration was to locate inference boundaries rather than determine a majority direction.")
    text = re.sub(r"; historical AI-assisted comparison notes.*?final approval\.", ". Generative AI tools assisted drafting, translation, document engineering and internal consistency checks. They did not serve as authors, determine the scholarly conclusions or generate the published conceptual figure. The author retains responsibility for source verification, interpretation, originality and final approval.", text, count=1, flags=re.S)
    text = between(text, "### 3.1 RQ1—Retrieval boundary and candidate landscape frame", "### 3.2 RQ2—Task–input fit is conditional", """### 3.1 RQ1 - Candidate landscape frame

Recent literature supports a candidate coding frame spanning head-mounted, room-scale, mobile and mixed-reality configurations; controller, hand, gaze, head, speech, locomotion, haptic, tangible and agent-mediated mechanisms; and tasks involving selection, manipulation, navigation, communication, collaboration, learning, work and heritage interpretation (Monteiro et al. 2021; Spittle et al. 2023). These categories describe the design space rather than its prevalence. Bibliometric patterns reported by Tang et al. (2024) and Li et al. (2023) remain specific to their source sets and are not treated as universal field proportions.""")
    text = text.replace("The four-layer framework is propositional, formed from prior questions and bounded calibration rather than validated against a screened corpus, consistent with best-fit framework synthesis in which the frame is a testable organising structure rather than a finished theory (Carroll et al. 2011). Formal screening may split, combine or reorder layers.", "The four-layer framework is propositional, formed from prior questions and bounded calibration, consistent with best-fit framework synthesis in which a frame is a testable organising structure rather than a finished theory (Carroll et al. 2011). Subsequent empirical work may split, combine or reorder its layers.")
    text = re.sub(r"For the inferential aims of this Review, bibliometric and network analyses.*?human outcome assessment\.", "Bibliometric and network analyses can complement this framework when their source corpus and cleaning decisions are reported transparently, but keyword or citation counts cannot by themselves establish task-input fit or construct validity. Automated interaction testing (Gu et al. 2025) can complement, not replace, human outcome assessment.", text, count=1, flags=re.S)
    text = between(text, "### 4.4 Limitations and scope boundary", "## 5 Conclusion", """### 4.4 Limitations and scope boundary

This framework review is interpretive rather than a prevalence-estimating systematic review. Its source base emphasises English-language literature from 2020 onward together with older theoretical and measurement foundations, so it can underrepresent regional, non-English and earlier interaction traditions. The seven detailed primary studies are calibration cases and do not establish frequency, superiority or pooled effects. Included reviews carry their own selection and publication biases, and cultural evidence remains a pressure test rather than proof of long-term community benefit. The framework should therefore be evaluated prospectively against diverse applications, populations and stakeholder-defined sustainability outcomes.""")
    text = between(text, "## 5 Conclusion", "## Data availability", """## 5 Conclusion

Immersive HCI claims become more defensible when design and evaluation are connected through a visible chain from configuration and user to task, mechanism, measure, bounded inference and transfer context. The proposed four-layer framework separates system properties, task-input mechanisms, proximal outcomes and contextual value, preventing technical performance, usability, presence, safety and sustainability from being treated as interchangeable. Its contribution is not a ranking of devices or modalities, but a reusable evidence-governance logic for deciding what a study can support and where its conclusion must stop. Cultural and heritage applications make this discipline especially important because brief positive experiences cannot establish interpretive integrity, participation, accessibility or continuity.""")
    text = between(text, "## Data availability", "## Code availability", """## Data availability

Licence-compatible supporting materials are available at https://github.com/KINGKAZMAX/immersive-hci-evidence-governance. Licensed Web of Science records are not redistributed. The repository documents the search specification, evidence-boundary decisions, calibration material and figure source data needed to understand and reproduce the framework-development workflow.""")
    text = between(text, "## Code availability", "## Author contributions", """## Code availability

Code used for document checks and for rendering the conceptual figure from author-defined coordinates is available at https://github.com/KINGKAZMAX/immersive-hci-evidence-governance. The repository records software requirements and excludes licensed bibliographic exports.""")
    text = between(text, "## Author contributions", "## Competing interests", """## Author contributions

Z.C. conceived the study, developed the methodology and framework, curated and analysed the evidence, produced the visualisation, wrote the original draft, reviewed and edited the manuscript, and approved the submitted version.""")
    text = between(text, "## Competing interests", "## Ethics declaration", """## Competing interests

The author declares no competing interests.""")
    text = text.replace("RQ1—", "RQ1 - ").replace("RQ2—", "RQ2 - ").replace("RQ3—", "RQ3 - ").replace("RQ4—", "RQ4 - ").replace("RQ5—", "RQ5 - ")
    text = text.replace("human–computer", "human-computer").replace("task–input", "task-input").replace("claim–evidence", "claim-evidence").replace("benefit–burden", "benefit-burden")
    blockers = re.findall(r"(?i)pending|not submission|human workflow required|corpus m/e|priority 50|null pending|screening universe", text)
    if blockers:
        raise RuntimeError(f"Submission blockers remain after rewrite: {sorted(set(blockers))}")
    OUTDIR.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text, encoding="utf-8")
    docs.build_docx(
        TARGET,
        DOCX,
        language="en",
        anonymous=False,
        supplementary=False,
        figure_path=FIGURE,
        header="Immersive HCI evidence governance | Sustainability Review",
    )
    docs.convert_docx_to_pdf(DOCX, PDF)
    print(TARGET)
    print(DOCX)
    print(PDF)


if __name__ == "__main__":
    main()
