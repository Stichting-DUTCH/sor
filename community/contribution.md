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
* **Label each requirement:** requirements that belong together share one green box, titled Requirement when it holds one requirement and Requirements when it holds more. Inside the box, each requirement starts with its own label, such as TCC-010. The label holds an anchor, such as `thin-common-cartridge#tcc-010`.
  * **Prefix per page:** TCC (Thin Common Cartridge), LTI (Learning Tools Interoperability), XAPI (Experience API), XR (XR device handover), SMD (Simulation module design), LA (Learning analytics), AS (Assessment) and CA (Curriculum alignment). A new page with requirements gets its own prefix.
  * **Number in steps of 10:** labels are numbered 010, 020, 030 and so on. A new requirement takes a free number between the labels of the requirements it belongs with, such as TCC-015, or the next step of 10 at the end of the page.
  * **Never reuse a label:** a label stays with its requirement when the requirement moves. The label of a removed requirement is not used again. The order of the labels therefore does not have to follow the order of the page.
  * **Label syntax:** in the GitBook editor, start the green box with a heading 3 holding Requirement or Requirements. Put a heading 3 holding the label above each requirement in the box, linked to the label in lower case. In Markdown this is `#### Requirements` as the first line inside the hint, and `#### <a href="#tcc-010" id="tcc-010">TCC-010</a>` above each requirement.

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
