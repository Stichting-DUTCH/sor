---
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Contribution

This section describes the contribution guidelines for this SoR.

* **Write in English:** the SoR is written in English, as the target audience includes international software developers.
* **Be precise:** state requirements, definitions, conditions, and exceptions explicitly.
* **Use normative language consistently:** use key words MUST, MUST NOT, SHOULD, SHOULD NOT, and MAY to indicate requirement levels as described in [RFC2119](https://www.rfc-editor.org/info/rfc2119/).
* **One concept, one term:** use a single preferred term of each concept. Each concept is defined in the [Glossary](../appendices/glossary.md).
* **Separate meaning from obligation:** definitions explain what something is; requirements explain what someone must do.
* **Write atomic requirements:** prefer one principle obligation per sentence or requirement.
* **Specify conditions explicitly:** state when, where and under which circumstances a requirement applies.
* **Make exceptions explicit:** never hide exceptions in vague wording or assumptions.
* **Use consistent structure:** apply the same hierarchy, section structure, requirement format and ordering throughout the document.
  * **Requirement structure:** \[Entitiy] + \[normative verb] + \[action] + \[object] + \[conditions] + \[exceptions]. An example is: A Vendor MUST provide the identifier in UTF-8 encoding.
  * **Use capitals for parties:** the SoR includes requirements for different parties. Each parties is referenced with a capital, such as Vendor and Educator.
  * **Entity definition:** an \[Entity] can be one of the parties, Vendor or Educator, or any other entity such as Simulation module, a Room or a Simulation trainer.
* **Distinguish normative from informative content:** clearly differentiate requirements from rationale, guidance, notes and examples.
* **Label each requirement:** requirements that belong together share one green box. Each requirement in the box starts with its label as inline code, such as `ECO-TCC-0010`. To link to a requirement, link to the section that holds its box, such as `thin-common-cartridge#register-and-update-simulation-module-metadata`.
  * **Label format:** `<CHAPTER>-<PAGE>-<NNNN>`, such as `CUR-AS-0030`, so the label shows which page holds the requirement.
  * **Chapter codes:** CUR (Curriculum), OPS (Learning operations), UX (User experience) and ECO (Digital ecosystem).
  * **Page codes:** CA (Curriculum alignment), SMD (Simulation module design), LA (Learning analytics), AS (Assessment), IMP (Implementation), EMP (Qualified employees), TF (Training facilities), SS (Support services), TC (Tutorials and cues), LOC (Locomotion), ACC (Accessibility), TCC (Thin Common Cartridge), LTI (Learning Tools Interoperability), XAPI (Experience API) and XR (XR device handover). A new page with requirements gets its own page code.
  * **Number in steps of ten:** labels are numbered 0010, 0020, 0030 and so on. A requirement added later between two existing requirements takes a free number in the gap, such as `ECO-TCC-0015`; at the end of the page it takes the next step of ten.
  * **Never reuse a label:** a label stays with its requirement when the requirement moves. The label of a removed requirement is not used again. The order of the labels therefore does not have to follow the order of the page.
  * **Label syntax:** in the GitBook editor, type the label as inline code at the start of the requirement, followed by a space. In Markdown this is `` `ECO-TCC-0010` A Vendor **MUST** offer ... ``. A bullet that holds a requirement gets the label after the bullet marker. A bullet list that only completes the requirement above it, without a key word of its own, gets no label.
  * **Requirements appendix:** the [Requirements](../appendices/requirements.md) appendix is generated from these labels after every change on `main`. Change a requirement on its own page, not in the appendix.

This is a normal text.

[This is a text with a link to a source.](contribution.md#documentation-guidelines)

> Use a > to indicate the text has been copied from another source. The source is always referenced on the first line.

{% hint style="info" %}
A grey box with an i explains is used to further elaborate on a topic described in the text above.
{% endhint %}

{% hint style="success" %}
A green box with a green check mark is used to explicitly state a requirement using normative language.
{% endhint %}

{% hint style="warning" icon="star" %}
A yellow box with a star is used to give an example.
{% endhint %}

{% hint style="danger" icon="person-digging" %}
A red box with a worker is used to explain work in progress.
{% endhint %}

* **Standardise technical notation:** adhere to the [formatting and naming conventions of OEAPI](https://oeapi.eu/v6.0/#/contributing/?id=formatting-naming-conventions) and the [NLgov REST API Design Rules](https://logius-standaarden.github.io/API-Design-Rules/).
* **Use a consistent tone:** professional, neutral, direct, impersonal and unambiguous; avoid marketing language, idioms and unnecessary verbosity.
* **Avoid subjective language:** avoid undefined terms such as _reasonable, appropriate, adequate, timely, normally,_ or _where possible_.
* **Review systematically:** every change should be checked for semantic, terminological, normative, technical and editorial consistency.
* **Apply modelling techniques consistently:** use the following modelling techniques and their notations:
  * [Archimate](https://www.opengroup.org/archimate-forum/archimate-overview) to model architectural conceptual and detailed designs.
  * [Mermaid sequence diagrams](https://mermaid.ai/open-source/syntax/sequenceDiagram.html) to model interaction flows.
  * Entity relationship diagrams to model data models.
* **Log changes:** record all changes in a change log with a date and short description.
