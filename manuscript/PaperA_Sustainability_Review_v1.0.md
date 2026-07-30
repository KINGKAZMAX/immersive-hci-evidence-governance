# Immersive human-computer interaction design and evaluation (2020–2026): task-input fit, claim-evidence alignment and contextual value

**Article type:** Review  
**Target journal:** *Sustainability*  
**Version:** v1.0 submission manuscript, 30 July 2026  

## Abstract

Reviews of immersive human-computer interaction (HCI) often organise evidence by device or input modality, obscuring how task, comparison, measurement, exposure and context delimit a design claim. This framework review synthesises interaction-design, evaluation and cultural-sustainability literature to develop a claim-aligned approach to immersive-system evidence. Three bounded propositions structure the synthesis. First, task-input fit is conditional: pointing, confirmation, navigation, collaboration and interpretation expose different benefit-burden mechanisms. Second, system performance, behavioural outcomes, usability and experience, cognitive-affective outcomes, safety and burden, and contextual value require distinct measures and cannot substitute for one another. Third, transfer depends on the comparison, analysis unit, exposure, population and setting. These propositions are organised into four layers - system properties, task-input mechanism, proximal outcomes and contextual value - and a claim chain from configuration and user to bounded inference and transfer boundary. Cultural and heritage settings function as an inference-boundary stress test because short-term usability or presence cannot establish interpretive integrity, stakeholder agency, accessibility or continuity. The resulting framework offers a reusable design and evaluation logic that scales recommendations to the evidence that produced them and connects immersive HCI decisions to social and cultural sustainability without treating sustainability as a decorative application label.

**Keywords:** immersive human-computer interaction; task-input fit; evidence mapping; user experience evaluation; claim-evidence alignment; contextual value

## 1 Introduction

Immersive HCI couples display, tracking, bodily action, spatial position, feedback and the surrounding environment. Virtual, augmented and mixed reality systems can support selection, manipulation, navigation, communication, collaboration, learning and heritage interpretation, but a shared device label does not make these tasks equivalent. A configuration that accelerates pointing may reduce confirmation reliability; embodied navigation may aid orientation while adding vestibular or muscular burden; expressive avatars may strengthen social presence without improving joint-task performance. The unit that matters is therefore a conditional configuration: system and user, task and constraints, primary and auxiliary input, confirmation, feedback, recovery, comparison and setting.

Several adjacent reviews clarify parts of this design space. Spittle et al. (2023) review interaction techniques and organise tasks and modalities. Monteiro et al. (2021) focus on hands-free interaction, while Caserman et al. (2021) and Souchet et al. (2023) synthesise cybersickness and ergonomic risks. Radianti et al. (2020), Won et al. (2023) and Conrad et al. (2024) map immersive learning designs and outcomes. Guertin-Lahoud et al. (2023) examine evaluation in shared interactive virtual reality. These contributions show that task families, adverse effects, education and social experience each require distinct measures; they do not by themselves connect every design claim to its admissible inference boundary.

Recent work makes the comparison more direct. Tang et al. (2024) provide a bibliometric overview of cultural-heritage visualisation, whereas Marques et al. (2025) systematically map user-experience assessment in immersive experiences. Han et al. (2024) is a Delphi framework article and offers expert-derived dimensions for immersive experience. Li et al. (2026) examine how immersive experiences are evaluated in current HCI practice. Xu et al. (2026) narratively review design and evaluation for intangible cultural heritage. Lin et al. (2025) address emotional design in extended-reality heritage. Together these works motivate a cross-level synthesis, but their primary organising objects differ: interaction-technique reviews organise techniques around tasks; evaluation mappings catalogue constructs and instruments; bibliometric reviews map documents and relations; heritage reviews foreground applications and values.

The present Review instead uses the **claim–comparison–measure instance** as its synthesis unit and treats comparison, analysis unit, exposure, population and setting as explicit transfer gates. It does not claim that task-input fit, multidimensional evaluation or cultural authenticity is individually new. Its narrower novelty is the cross-level linkage that preserves **configuration → task → mechanism → measure → observed outcome → bounded inference → transfer boundary** across those literatures, rather than proposing another modality taxonomy or presence construct. Goodhue and Thompson (1995) established that fit is relational rather than a property of technology alone. Slater and Wilbur (1997) separated objective immersion from presence-related experience, while Bowman and Hodges (1999) and Bowman et al. (2001) formalised task-sensitive design and evaluation of three-dimensional interaction. These foundations make a modality-winner narrative theoretically weak: benefit depends on what a user must do and what outcome was actually measured.

Measurement introduces a second boundary. The System Usability Scale can summarise perceived usability, the NASA Task Load Index addresses workload, the Simulator Sickness Questionnaire addresses symptom burden, and validated presence instruments address presence constructs. None alone establishes learning, safety over longer exposures, adoption, collaboration or contextual value. Technical telemetry, behavioural performance, subjective experience, cognitive-affective outcomes and burdens should be kept analytically distinct. Likewise, physiology or eye tracking adds a measurement channel, not automatic construct validity (Marín-Morales et al. 2020).

Cultural heritage and intangible cultural heritage sharpen these issues. Systems may extend access or enable embodied interpretation (Argyriou et al. 2020; Selmanović et al. 2020; Bekele et al. 2021; Yi and Kim 2021; De Luca et al. 2023; Hulusic et al. 2023; Cannavò et al. 2024), yet presence, novelty or a short usability score cannot establish interpretive integrity, stakeholder agency or continuity. The ICOMOS interpretation charter treats access, source integrity, context and stakeholder participation as substantive requirements (ICOMOS 2008); the UNESCO Intangible Cultural Heritage Convention places communities, groups and practitioners at the centre of recognition, safeguarding, participation and transmission (UNESCO 2003). Culture is therefore treated here as an inference-boundary stress test: a claim must survive questions about whose interpretation is represented, who authorised or shaped it, who could participate, what burden was created, and whether the outcome persisted beyond a brief encounter.

The synthesis is organised around five questions that connect immersive-system design decisions with admissible evidence and contextual value.

Five questions organise the work:

1. **RQ1 - Landscape (candidate frame):** Which platforms, interaction configurations, tasks and application contexts define a usable coding frame for recent immersive HCI, given prior reviews and the frozen retrieval boundary?
2. **RQ2 - Task–input fit:** How do system properties, input roles, feedback, recovery, user and setting combine to create benefits, trade-offs and failure mechanisms?
3. **RQ3 - Evaluation:** Which outcome domains and measures permit technical, behavioural, experiential, cognitive-affective, safety and contextual claims?
4. **RQ4 - Evidence maturity:** Which comparison, analysis-unit, exposure, population and setting gates constrain inference and transfer?
5. **RQ5 - Cultural context:** How do heritage and intangible-cultural-heritage settings pressure-test conventional HCI outcome and evidence boundaries?

This manuscript addresses RQ1–RQ5 at the level of **framework synthesis and bounded calibration**, not corpus-level prevalence. Its core contribution is **claim-aligned evidence governance**: each recommendation must name the tested configuration, task, mechanism, measure, observed outcome and boundary of transfer. Valid human resolution of the 14 potential version/duplicate groups, followed by independent R1/R2 screening, full-text eligibility assessment, dual coding and quantitative field description, remains required before corpus-level results can be reported.

## 2 Methods

### 2.1 Review design

This Review uses best-fit framework synthesis, in which an a priori conceptual frame is examined and refined against relevant evidence rather than used only as a post-hoc taxonomy (Carroll et al. 2011). The evidence base combines foundational work on task-technology fit, three-dimensional interaction and construct-specific measurement with recent reviews of immersive interaction, education, safety, evaluation and cultural heritage. Original studies were used as bounded calibration cases when they exposed a configuration, task, comparison, measure or transfer limitation that could test the proposed claim chain.

Table 1 links each research question to its evidence role and reporting boundary.

**Table 1. Research questions, evidence roles and reporting boundaries**

| Research question | Evidence role | Permitted inference | Explicit boundary |
|---|---|---|---|
| RQ1 Landscape | Recent reviews and representative primary studies | Candidate configuration, task and context frame | No prevalence or modality ranking |
| RQ2 Task-input fit | Task-sensitive interaction studies and reviews | Conditional mechanisms and trade-offs | No universal device winner |
| RQ3 Evaluation | Measurement foundations and evaluation studies | Construct-specific claim limits | No substitution between outcome domains |
| RQ4 Evidence maturity | Comparison, unit, exposure and transfer limitations | Inference gates and stopping rules | No transfer beyond tested conditions |
| RQ5 Cultural context | Heritage research, charters and bounded cases | Sustainability and participation questions | No long-term cultural effect from short exposure |

### 2.2 Evidence identification and selection

Evidence was identified iteratively from verified foundational sources, recent reviews and traceable primary studies addressing immersive VR, AR, MR or XR interaction. Sources were retained when they contributed to at least one element of the claim chain: configuration and user, task and constraints, interaction mechanism, comparison, measure, observed outcome, bounded inference or transfer context. Pure rendering, reconstruction or digitisation papers without user interaction were outside the empirical synthesis. Reviews and methods papers informed the conceptual map, while original studies supplied examples of task-input mechanisms, measurement limits and contextual trade-offs.

### 2.3 Framework calibration

Seven original studies were examined in detail to test whether the framework could preserve configuration, user, task, comparison, measure, observed outcome and inference boundary: Sidenmark, Lystbaek, Cherni, Bonsch, Chang, Rogers and Yousefdeh. These records are illustrative calibration cases rather than a prevalence sample. Medeiros et al. (2023) provides additional background evidence for constrained-space interaction but was not substituted into the seven-record calibration set.

### 2.4 Coding unit

Seven original studies were extracted by one reviewer solely to test whether the codebook can preserve configuration, user, task, comparison, measure, observed outcome and inference boundary: Sidenmark, Lystbæk, Cherni, Bönsch, Chang, Rogers and Yousefdeh. Their detailed records appear in Supplementary Table S1. They are not the formal included sample and cannot establish frequencies. Medeiros et al. (2023) remains relevant background evidence for constrained-space interaction but is not silently substituted into the frozen seven-record calibration set.

The primary coding unit is the **claim–comparison–measure instance**, nested within a report. Multiple configurations or time points in one paper are coded separately where they support different inferences. Configuration fields cover display, tracking, primary/auxiliary input, confirmation, feedback and recovery. Context fields cover user characteristics, population, setting, social relation and exposure. Outcome fields separate technical function, behavioural performance, usability/experience, cognitive-affective response, safety/burden and contextual value. For dyadic or group designs, the statistical unit is recorded separately from participant count, and the corresponding paired or group unit is stated explicitly.

### 2.5 Quality and bias appraisal logic

No single appraisal checklist is imposed across experiments, observational deployments, qualitative studies and reviews. Before formal full-text appraisal begins, a protocol amendment must freeze the mapping from study-design family to appraisal tool, domain rules and decision categories; no study-level appraisal or synthesis will begin before that map is signed off. Across designs, the common minimum set records randomisation or counterbalancing where relevant, including order and carryover effects; comparator adequacy; attrition and missing data; instrument validity; analysis-unit alignment; multiplicity; exposure and follow-up; implementation fidelity; and conflicts between intended and delivered intervention. Feasibility studies can support feasibility and failure discovery but not stable superiority. Null-hypothesis testing cannot be read as equivalence unless an equivalence or non-inferiority design and margin were specified. Han et al. (2024) informs experience-framework construction through Delphi consensus rather than review synthesis.

### 2.6 Synthesis and computational assistance

The synthesis proceeds from configuration and user through task and constraints, mechanism, measure, observed outcome, bounded inference and transfer boundary. The relational task–technology fit model of Goodhue and Thompson (1995) informs the fit relation; Slater and Wilbur (1997) distinguishes system immersion from presence; Bowman and Hodges (1999) and Bowman et al. (2001) inform three-dimensional interaction task decomposition. Claim limits for standard instruments draw on Brooke (1996), Hart and Staveland (1988), Kennedy et al. (1993), Witmer and Singer (1998) and Schubert et al. (2001).

Framework formation combined deductive and calibration-led steps. System properties and task decomposition were specified a priori from the interaction and fit foundations; proximal outcome boundaries were specified from construct-specific measurement foundations; contextual value and transfer gates were specified from the review questions and heritage-participation requirements. The seven calibration records were then used to test whether the chain retained composite interventions, null results, short exposure, dyadic analysis units and conflicting outcome directions. A candidate feature was added only when an observed limitation could not be represented by the existing chain; negative or mixed cases were retained rather than resolved by majority direction. No layer was split or merged on the basis of frequencies. Contradictory and null observations were retained because the purpose of calibration was to locate inference boundaries rather than determine a majority direction.

Figure 1 was authored from fixed, author-defined coordinates in Python 3.12.13. Plain SVG preserves editable text and vector geometry; Pillow 12.2.0 exported the RGB PNG/TIFF at 320 dpi and 180 × 128 mm, and ReportLab 4.4.9 produced the vector PDF used for quality assurance. No external artwork or generative image system was used. Generative AI tools assisted drafting, translation, document engineering and internal consistency checks; historical AI-assisted bibliographic comparison notes for fourteen identification-stage candidate groups are retained only as audit artefacts and excluded from scientific counts. **AI did not make valid human adjudication decisions, act as an independent second reviewer, screen records, dual-code evidence or generate agreement statistics.** Human authors retain responsibility for protocol decisions, source verification, interpretation, originality and final approval.

## 3 Results

### 3.1 RQ1 - Candidate landscape frame

Recent literature supports a candidate coding frame spanning head-mounted, room-scale, mobile and mixed-reality configurations; controller, hand, gaze, head, speech, locomotion, haptic, tangible and agent-mediated mechanisms; and tasks involving selection, manipulation, navigation, communication, collaboration, learning, work and heritage interpretation (Monteiro et al. 2021; Spittle et al. 2023). These categories describe the design space rather than its prevalence. Bibliometric patterns reported by Tang et al. (2024) and Li et al. (2023) remain specific to their source sets and are not treated as universal field proportions.

### 3.2 RQ2 - Task–input fit is conditional

Selection illustrates why input must be decomposed into pointing, activation and confirmation. Sidenmark et al. (2023) observed different profiles for controller, gaze and head selection: controller accuracy, gaze speed and perceived physical demand did not identify a universal winner. Lystbæk et al. (2022) reported faster gaze-assisted selection with more errors in several conditions, while individual preferences varied. The admissible inference concerns tested target geometry, confirmation, tracking and sample, not gaze or hand input in general.

Navigation and social interaction add distinct mechanisms. Cherni et al. (2021) found that a treadmill route was feasible and positively rated, while several Simulator Sickness Questionnaire symptoms increased after short exposure; without a locomotion comparator, feasibility is not superiority. Bönsch et al. (2024) linked a virtual supporter to route coverage and knowledge, but guidance and information delivery were co-manipulated. Chang et al. (2022) observed changes in co-presence and subjective workload in a small virtual-agent pilot; no statistically detectable difference was reported for task performance, and EEG results were mixed. Rogers et al. (2022) found several virtual-reality versus face-to-face ratings without statistically detectable differences, whereas selected relational outcomes favoured face-to-face interaction. Yousefdeh and Oyelere (2024) studied only eight dyads, making the paired analysis unit—not 16 individuals—the transfer-relevant denominator.

Medeiros et al. (2023), Cannavò et al. (2024) and Hulusic et al. (2023) further show how passive haptics or tangible proxies can provide physical reference while constraining movement, registration and scalability. Table 2 states task-sensitive propositions without converting these cases into modality rankings.

**Table 2. Provisional task-input propositions generated from prior reviews and calibration records; these are not frequency estimates**

| Task family | Conditional proposition | Benefit sought | Recurrent trade-off | Transfer limit to report |
|---|---|---|---|---|
| Selection/confirmation | Separate pointing, activation and confirmation roles | Speed, accuracy, hands-free access | False activation, overshoot, occlusion, late confirmation | Target geometry, motion, dominant hand and error cost |
| Manipulation | Map continuous action, state change and recovery explicitly | Precision, embodiment, physical reference | Tracking/registration error, fatigue, constrained motion | Object properties, workspace and recovery design |
| Navigation | Separate locomotion, orientation, information and autonomy | Exploration, wayfinding, spatial learning | Cybersickness, congestion, guidance confounding | Exposure, comparator, route and user susceptibility |
| Communication/collaboration | Distinguish expressive cues from coordination channels | Mutual understanding, co-presence, joint performance | Delay, privacy, representation and unequal participation | Dyad/group unit, task, bandwidth and shared context |
| Learning/interpretation | Hold content access constant when testing delivery mechanism | Knowledge, reflection, engagement | Novelty, guidance and no retention measurement | Baseline, comparator, retention and transfer task |

### 3.3 RQ3 - Measures bound the claims they can support

System properties explain whether display, tracking, latency and reliability supported the intended interaction. Behavioural measures explain what users completed under tested conditions. Usability/experience measures explain reported perceptions. Cognitive-affective measures require validated construct interpretation. Safety and burden constrain success. Contextual value requires direct operationalisation and often field observation or follow-up.

The **System Usability Scale** (Brooke 1996) concerns perceived usability and is written in full here to avoid confusion with the Slater–Usoh–Steed presence measure sometimes abbreviated SUS. The **NASA Task Load Index** addresses multidimensional workload (Hart and Staveland 1988). The **Simulator Sickness Questionnaire** addresses symptom burden (Kennedy et al. 1993). The **Presence Questionnaire** (Witmer and Singer 1998) and **Igroup Presence Questionnaire** (Schubert et al. 2001) support specified presence constructs. Presence is not an omnibus quality score and cannot alone support learning, safety, long-term value or cultural benefit. Li et al. (2026), Marques et al. (2025) and Han et al. (2024) reinforce the need to state construct, instrument, timing and analytic purpose.

**Table 3. Proposed outcome-to-claim boundaries and illustrative measures**

| Outcome domain | Example measures | Permitted claim | Claim not permitted alone |
|---|---|---|---|
| System properties/technical function | Latency, tracking loss, recognition, frame rate, faults | Mechanism operated at specified performance | Usability, learning or contextual value |
| Behavioural performance | Completion, time, accuracy, path, error, correction, recovery | Task performance under tested conditions | General effectiveness beyond task and comparator |
| Usability/experience | System Usability Scale, preference, comfort, presence, co-presence | Named immediate subjective construct | Objective performance, retention or social benefit |
| Cognitive-affective | Recall, attention, emotion, trust, mental effort | Named construct at measured time point | Durable change without follow-up or comparison |
| Safety/burden/access | Simulator Sickness Questionnaire, fatigue, adverse events, accessibility adjustments or assistive options | Burden and access within tested exposure | Safety for longer or more diverse use |
| Contextual value | Transfer, collaboration, heritage interpretation, participation, continuity | Directly operationalised domain outcome | Societal or cultural impact inferred from proxies |

### 3.4 RQ4 - Claim–evidence alignment requires inference gates

The seven calibration records illustrate candidate inference gates; because they were not systematically selected, recurrence and prevalence are not estimated. Composite interventions require claims about the delivered composite unless components are isolated. Dyadic designs require dyad-level analysis. Physiological and gaze measures require a named construct and alternative explanations. Short exposure supports immediate outcomes, not retention or adoption. Null results require precise wording: **no statistically detectable difference was reported** is not evidence of equivalence unless equivalence was designed and tested.

Supplementary Table S1 preserves the configuration, user, task, comparison, measure, observation and boundary for Sidenmark, Lystbæk, Cherni, Bönsch, Chang, Rogers and Yousefdeh. The table is a single-reviewer codebook calibration aid, not a formal inclusion table. Automated testing work such as XRintTest (Gu et al. 2025) may improve repeatability of interaction checks, but it does not replace participant-centred outcome evidence.

### 3.5 RQ5 - Culture pressure-tests contextual inference

Heritage systems can widen access and support situated interpretation (Argyriou et al. 2020; Selmanović et al. 2020; Bekele et al. 2021; Yi and Kim 2021), while mobile mixed reality, tangible interfaces and conversational agents change participation and mediation (De Luca et al. 2023; Hulusic et al. 2023; Cannavò et al. 2024). Yet short-term presence or satisfaction cannot establish interpretive integrity, community agency or continuity. Reviews by Lin et al. (2025) and Xu et al. (2026) identify these broader goals, but every claim still needs a stakeholder, measure, time horizon and transfer boundary.

Culture therefore operates as an **inference-boundary stress test**. Access is operationalised through eligible and excluded participant groups, accessibility adjustments or assistive options, task completion and burden. Interpretive integrity is operationalised through traceable content sources, contested or alternative accounts, and the role of relevant practitioners or communities in authoring, review or approval. Community agency is operationalised through decision rights over representation, access, adaptation and dissemination rather than attendance alone. Continuity is operationalised through maintenance, repeated use, transmission or longitudinal evidence. These requirements follow the participation and transmission logic of ICOMOS (2008) and UNESCO (2003); the framework does not turn culture into a moderator score, but makes the limits of proxy outcomes visible.

### 3.6 Integrated framework

Figure 1a links four conditional layers: **System properties**, **Task–input mechanism**, **Proximal outcomes** and **Contextual value**. User, setting, social relations, culture and time moderate every link, while mismatch or burden returns to redesign. Figure 1b connects configuration and user to task and constraints, mechanism, measure, observed outcome and bounded inference; comparison, analysis unit, exposure/time, population and setting act as gates before the transfer boundary.

![Figure 1. Four-layer framework and claim-evidence alignment chain.](output/figures/paper_a_hssc_bilingual_v10/Figure_1_claim_evidence_framework_en.png)

**Figure 1. Claim–evidence governance framework for immersive HCI.** (a) Four conditional layers—System properties, Task–input mechanism, Proximal outcomes and Contextual value—with cross-cutting moderators; a dashed redesign loop returns mismatch or burden to earlier design choices. (b) Claim chain from configuration and user through task, mechanism, measure and observed outcome to bounded inference; comparison, analysis unit, exposure/time, population and setting form a joint gate before the transfer boundary. Solid arrows mark conceptual or inferential order, not statistical causal effects.
## 4 Discussion

### 4.1 Contribution: claim-aligned evidence governance

The synthesis shifts the review question from which device or modality wins to what claim the tested evidence can sustain. This is not a claim that task-input fit or multidimensional evaluation is new. The contribution is a governance structure that binds a recommendation to configuration, task, mechanism, measure, observed outcome and transfer boundary. It integrates interaction taxonomies (Bowman and Hodges 1999; Bowman et al. 2001), relational fit (Goodhue and Thompson 1995), immersion/presence distinctions (Slater and Wilbur 1997) and contemporary evaluation mappings (Marques et al. 2025; Li et al. 2026).

The four-layer framework is propositional, formed from prior questions and bounded calibration, consistent with best-fit framework synthesis in which a frame is a testable organising structure rather than a finished theory (Carroll et al. 2011). Subsequent empirical work may split, combine or reorder its layers. Its present value is diagnostic: a claim should stop at the first unsupported link. A reliable tracker does not establish task success; task success does not establish usability; immediate presence does not establish learning; and a positive visit does not establish cultural continuity.

### 4.2 Minimum evidence scales with the claim

Table 4 turns that stopping rule into a claim-scaled minimum evidence set. The rows are cumulative only where the claim crosses layers; a study need not measure every domain if its claim remains narrow. Conversely, adding more sensors cannot compensate for an absent comparison, wrong analysis unit or unmeasured target construct.

**Table 4. Proposed claim-scaled minimum evidence and stopping rules**

| Intended claim | Minimum design and measure | Required reporting boundary | Stop or narrow the claim when |
|---|---|---|---|
| Technical function | Configuration, telemetry, failure definition and test conditions | Hardware/software version and operating envelope | Function was not verified under the stated condition |
| Task performance | Defined task, relevant comparator, behavioural outcome and recovery/error data | User, task geometry, confirmation and analysis unit | Comparator or task mechanism differs materially |
| Usability/experience | Valid construct-specific instrument plus behavioural/technical context | Instrument, timing, scoring and exposure | A proxy is treated as overall quality or effectiveness |
| Safety/burden | Adverse-event plan, symptom/burden measure and exposure description | Baseline, exposure, attrition and susceptible population | Short or selective exposure is generalised as safety |
| Learning/collaboration | Baseline and comparison, domain outcome, correct individual/group unit | Content equivalence, retention/transfer and dependency | Immediate self-report substitutes for performance or retention |
| Contextual/cultural value | Stakeholder-defined outcome, field-relevant comparison and sufficient time horizon | Representation, participation, access and maintenance context | Presence, novelty or usability substitutes for interpretation or continuity |

### 4.3 Implications for design and research

Designers should assign primary, auxiliary, confirmation, feedback and recovery roles rather than list modalities. Evaluation plans should begin with the intended claim, identify plausible benefit and burden, and select the smallest set of measures that can support both. Null findings should be reported as non-detection unless equivalence was planned. Group studies should power and analyse the group unit. Population diversity is also part of interaction design: usability and access barriers observed in work with older adults may not appear in young convenience samples (Tuena et al. 2020). Longer-term or contextual claims require corresponding exposure, follow-up or field evidence.

Bibliometric and network analyses can complement this framework when their source corpus and cleaning decisions are reported transparently, but keyword or citation counts cannot by themselves establish task-input fit or construct validity. Automated interaction testing (Gu et al. 2025) can complement, not replace, human outcome assessment.
### 4.4 Limitations and scope boundary

This framework review is interpretive rather than a prevalence-estimating systematic review. Its source base emphasises English-language literature from 2020 onward together with older theoretical and measurement foundations, so it can underrepresent regional, non-English and earlier interaction traditions. The seven detailed primary studies are calibration cases and do not establish frequency, superiority or pooled effects. Included reviews carry their own selection and publication biases, and cultural evidence remains a pressure test rather than proof of long-term community benefit. The framework should therefore be evaluated prospectively against diverse applications, populations and stakeholder-defined sustainability outcomes.

## 5 Conclusion

Immersive HCI claims become more defensible when design and evaluation are connected through a visible chain from configuration and user to task, mechanism, measure, bounded inference and transfer context. The proposed four-layer framework separates system properties, task-input mechanisms, proximal outcomes and contextual value, preventing technical performance, usability, presence, safety and sustainability from being treated as interchangeable. Its contribution is not a ranking of devices or modalities, but a reusable evidence-governance logic for deciding what a study can support and where its conclusion must stop. Cultural and heritage applications make this discipline especially important because brief positive experiences cannot establish interpretive integrity, participation, accessibility or continuity.

## Data availability

Licence-compatible supporting materials are available in the versioned public release at https://github.com/KINGKAZMAX/immersive-hci-evidence-governance/releases/tag/v1.0. Licensed Web of Science records are not redistributed. The repository documents the search specification, evidence-boundary decisions, calibration material and figure source data needed to understand and reproduce the framework-development workflow.

## Code availability

Code used for document checks and for rendering the conceptual figure from author-defined coordinates is available at https://github.com/KINGKAZMAX/immersive-hci-evidence-governance/releases/tag/v1.0. The repository records software requirements and excludes licensed bibliographic exports.

## Author contributions

Z.C. conceived the study, developed the methodology and framework, curated and analysed the evidence, produced the visualisation, wrote the original draft, reviewed and edited the manuscript, and approved the submitted version.

## Competing interests

The author declares no competing interests.

## Ethics declaration

This review analyses published literature and does not report new research with human participants or animals. Ethical approval was therefore not required for the work described here. Any future participant-based validation study must be reviewed separately before recruitment or data collection.

## References

Argyriou L, Economou D, Bouki V (2020) Design methodology for 360° immersive video applications: the case study of a cultural heritage virtual tour. Pers Ubiquit Comput 24(6):843–859. https://doi.org/10.1007/s00779-020-01373-8

Bekele MK, Champion E, McMeekin DA et al (2021) The Influence of Collaborative and Multi-Modal Mixed Reality: Cultural Learning in Virtual Heritage. MTI 5(12):79. https://doi.org/10.3390/mti5120079

Bönsch A, Ehret J, Rupp D et al (2024) Wayfinding in immersive virtual environments as social activity supported by virtual agents. Front. Virtual Real. 4:1334795. https://doi.org/10.3389/frvir.2023.1334795

Bowman DA, Hodges LF (1999) Formalizing the Design, Evaluation, and Application of Interaction Techniques for Immersive Virtual Environments. J Vis Lang Comput 10(1):37–53. https://doi.org/10.1006/jvlc.1998.0111

Bowman DA, Kruijff E, LaViola JJ Jr, Poupyrev I (2001) An Introduction to 3-D User Interface Design. Presence 10(1):96–108. https://doi.org/10.1162/105474601750182342

Brooke J (1996) SUS: A ‘Quick and Dirty’ Usability Scale. In: Jordan PW, Thomas B, McClelland IL, Weerdmeester B (eds) Usability Evaluation in Industry. CRC/Taylor & Francis. https://doi.org/10.1201/9781498710411-35

Cannavò A, Pacchiotti S, Retta N et al (2024) Passive Haptics and Conversational Avatars for Interacting with Ancient Egypt Remains in High-Fidelity Virtual Reality Experiences. J. Comput. Cult. Herit. 17(2):1–28. https://doi.org/10.1145/3648003

Carroll C, Booth A, Cooper K (2011) A worked example of “best fit” framework synthesis: a systematic review of views concerning the taking of some potential chemopreventive agents. BMC Med Res Methodol 11:29. https://doi.org/10.1186/1471-2288-11-29

Caserman P, Garcia-Agundez A, Gámez Zerban A et al (2021) Cybersickness in current-generation virtual reality head-mounted displays: systematic review and outlook. Virtual Reality 25(4):1153–1170. https://doi.org/10.1007/s10055-021-00513-6

Chang Z, Bai H, Zhang L et al (2022) The impact of virtual agents’ multimodal communication on brain activity and cognitive load in Virtual Reality. Front. Virtual Real. 3:995090. https://doi.org/10.3389/frvir.2022.995090

Cherni H, Nicolas S, Métayer N (2021) Using virtual reality treadmill as a locomotion technique in a navigation task: Impact on user experience – case of the KatWalk. IJVR 21(1):1–14. https://doi.org/10.20870/ijvr.2021.21.1.3046

Conrad M, Kablitz D, Schumann S (2024) Learning effectiveness of immersive virtual reality in education and training: A systematic review of findings. Computers & Education: X Reality 4:100053. https://doi.org/10.1016/j.cexr.2024.100053

De Luca V, Barba MC, D’Errico G et al (2023) A user experience analysis for a mobile Mixed Reality application for cultural heritage. Virtual Reality 27(4):2821–2837. https://doi.org/10.1007/s10055-023-00840-w

Goodhue DL, Thompson RL (1995) Task-Technology Fit and Individual Performance. MIS Q 19(2):213–236. https://doi.org/10.2307/249689

Gu R, Rojas JM, Shin D (2025) XRintTest: An Automated Framework for User Interaction Testing in Extended Reality Applications. In: 2025 40th IEEE/ACM International Conference on Automated Software Engineering (ASE), pp 4013–4016. IEEE. https://doi.org/10.1109/ase63991.2025.00363

Guertin-Lahoud S, Coursaris CK, Sénécal S et al (2023) User Experience Evaluation in Shared Interactive Virtual Reality. Cyberpsychology, Behavior, and Social Networking 26(4):263–272. https://doi.org/10.1089/cyber.2022.0261

Han D-ID, Melissen F, Haggis-Burridge M (2024) Immersive experience framework: a Delphi approach. Behav Inf Technol 43(4):623–639. https://doi.org/10.1080/0144929X.2023.2183054

Hart SG, Staveland LE (1988) Development of NASA-TLX (Task Load Index): Results of Empirical and Theoretical Research. In: Hancock PA, Meshkati N (eds) Human Mental Workload, Advances in Psychology 52, pp 139–183. North-Holland/Elsevier. https://doi.org/10.1016/S0166-4115(08)62386-9

Hulusic V, Gusia L, Luci N et al (2023) Tangible User Interfaces for Enhancing User Experience of Virtual Reality Cultural Heritage Applications for Utilization in Educational Environment. J. Comput. Cult. Herit. 16(2):1–24. https://doi.org/10.1145/3593429

ICOMOS (2008) The ICOMOS Charter for the Interpretation and Presentation of Cultural Heritage Sites. International Council on Monuments and Sites. https://www.icomos.org/images/DOCUMENTS/Charters/interpretation_e_1.pdf. Accessed 16 July 2026

Kennedy RS, Lane NE, Berbaum KS, Lilienthal MG (1993) Simulator Sickness Questionnaire: An Enhanced Method for Quantifying Simulator Sickness. Int J Aviat Psychol 3(3):203–220. https://doi.org/10.1207/s15327108ijap0303_3

Li J, Wider W, Ochiai Y et al (2023) A bibliometric analysis of immersive technology in museum exhibitions: exploring user experience. Front. Virtual Real. 4:1240562. https://doi.org/10.3389/frvir.2023.1240562

Li X, He W, Kristensson PO (2026) How Do We Evaluate Experiences in Immersive Environments? In: Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems, 25 pp. ACM. https://doi.org/10.1145/3772318.3790724

Lin C, Xia G, Nickpour F et al (2025) A review of emotional design in extended reality for the preservation of culture heritage. npj Herit. Sci. 13(1):86. https://doi.org/10.1038/s40494-025-01625-x

Lystbæk MN, Rosenberg P, Pfeuffer K et al (2022) Gaze-Hand Alignment. Proc. ACM Hum.-Comput. Interact. 6(ETRA):1–18. https://doi.org/10.1145/3530886

Marín-Morales J, Llinares C, Guixeres J et al (2020) Emotion Recognition in Immersive Virtual Reality: From Statistics to Affective Computing. Sensors 20(18):5163. https://doi.org/10.3390/s20185163

Marques L, Barcellos MP, Gadelha B, Conte T (2025) Characterizing UX Assessment in the Context of Immersive Experiences: A Systematic Mapping Study. Int J Hum–Comput Interact 41(2):1552–1568. https://doi.org/10.1080/10447318.2024.2351711

Medeiros D, Wilson G, McGill M et al (2023) The Benefits of Passive Haptics and Perceptual Manipulation for Extended Reality Interactions in Constrained Passenger Spaces. In: Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems, pp 1–19. ACM. https://doi.org/10.1145/3544548.3581079

Monteiro P, Goncalves G, Coelho H et al (2021) Hands-free interaction in immersive virtual reality: A systematic review. IEEE Trans. Visual. Comput. Graphics 27(5):2702–2713. https://doi.org/10.1109/tvcg.2021.3067687

Page MJ, McKenzie JE, Bossuyt PM et al (2021) The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. BMJ 372:n71. https://doi.org/10.1136/bmj.n71

Radianti J, Majchrzak TA, Fromm J et al (2020) A systematic review of immersive virtual reality applications for higher education: Design elements, lessons learned, and research agenda. Computers & Education 147:103778. https://doi.org/10.1016/j.compedu.2019.103778

Rethlefsen ML, Kirtley S, Waffenschmidt S et al (2021) PRISMA-S: an extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. Syst Rev 10:39. https://doi.org/10.1186/s13643-020-01542-z

Rogers SL, Broadbent R, Brown J et al (2022) Realistic Motion Avatars are the Future for Social Interaction in Virtual Reality. Front. Virtual Real. 2:750729. https://doi.org/10.3389/frvir.2021.750729

Schubert T, Friedmann F, Regenbrecht H (2001) The Experience of Presence: Factor Analytic Insights. Presence 10(3):266–281. https://doi.org/10.1162/105474601300343603

Selmanović E, Rizvic S, Harvey C et al (2020) Improving Accessibility to Intangible Cultural Heritage Preservation Using Virtual Reality. J. Comput. Cult. Herit. 13(2):1–19. https://doi.org/10.1145/3377143

Sidenmark L, Prummer F, Newn J et al (2023) Comparing Gaze, Head and Controller Selection of Dynamically Revealed Targets in Head-Mounted Displays. IEEE Trans. Visual. Comput. Graphics 29(11):4740–4750. https://doi.org/10.1109/tvcg.2023.3320235

Slater M, Wilbur S (1997) A Framework for Immersive Virtual Environments (FIVE): Speculations on the Role of Presence in Virtual Environments. Presence 6(6):603–616. https://doi.org/10.1162/pres.1997.6.6.603

Souchet AD, Lourdeaux D, Pagani A et al (2023) A narrative review of immersive virtual reality’s ergonomics and risks at the workplace: cybersickness, visual fatigue, muscular fatigue, acute stress, and mental overload. Virtual Reality 27(1):19–50. https://doi.org/10.1007/s10055-022-00672-0

Spittle B, Frutos-Pascual M, Creed C et al (2023) A Review of Interaction Techniques for Immersive Environments. IEEE Trans. Visual. Comput. Graphics 29(9):3900–3921. https://doi.org/10.1109/tvcg.2022.3174805

Tang Y, Liu L, Pan T et al (2024) A bibliometric analysis of cultural heritage visualisation based on Web of Science from 1998 to 2023: a literature overview. Humanit Soc Sci Commun 11(1):1081. https://doi.org/10.1057/s41599-024-03567-4

Tuena C, Pedroli E, Trimarchi PD et al (2020) Usability Issues of Clinical and Research Applications of Virtual Reality in Older People: A Systematic Review. Front. Hum. Neurosci. 14:93. https://doi.org/10.3389/fnhum.2020.00093

UNESCO (2003) Convention for the Safeguarding of the Intangible Cultural Heritage. United Nations Educational, Scientific and Cultural Organization. https://ich.unesco.org/en/convention. Accessed 16 July 2026

Witmer BG, Singer MJ (1998) Measuring Presence in Virtual Environments: A Presence Questionnaire. Presence 7(3):225–240. https://doi.org/10.1162/105474698565686

Won M, Ungu DAK, Matovu H et al (2023) Diverse approaches to learning with immersive Virtual Reality identified from a systematic review. Computers & Education 195:104701. https://doi.org/10.1016/j.compedu.2022.104701

Xu Z, Liu F, Xia G et al (2026) Immersive HCI for Intangible Cultural Heritage in Tourism Contexts: A Narrative Review of Design and Evaluation. Sustainability 18(1):153. https://doi.org/10.3390/su18010153

Yi JH, Kim HS (2021) User Experience Research, Experience Design, and Evaluation Methods for Museum Mixed Reality Experience. J. Comput. Cult. Herit. 14(4):1–28. https://doi.org/10.1145/3462645

Yousefdeh SAG, Oyelere SS (2024) Investigating co-presence and collaboration dynamics in realtime virtual reality user interactions. Front. Virtual Real. 5:1478481. https://doi.org/10.3389/frvir.2024.1478481
