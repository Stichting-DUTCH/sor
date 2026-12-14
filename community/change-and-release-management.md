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

# Change and release management

The SoR is a continuously maintained document that is updated in response to new insights, Educator of Vendor feedback, market developments, and changes in legislation, standards, or implementation experience.

To ensure transparency, consistency, and traceability, all changes to the SoR shall follow a clearly defined change and release management process. This process provides a structured approach for proposing, evaluating, approving, implementing, and publishing Requests for Changes (RFCs), ensuring that all updates are managed in a controlled and consistent manner.

### Roles and responsibilities

The change and release management process establishes a clear separation of responsibilities between the SoR governance body and its intended users, namely Educators and Vendors. This separation ensures that proposed changes are handled efficiently and objectively, while safeguarding transparency, quality, and meaningful stakeholder involvement throughout the process.

The roles and responsibilities in the change and release management process are described in the (expandable) box below.

<details>

<summary>Roles and responsibilities</summary>

<table><thead><tr><th width="129.52734375">Role</th><th width="211.91796875">Description</th><th>Responsibilities</th></tr></thead><tbody><tr><td>Submitter</td><td>Any individual related to an Educator or Vendor applying or implementing the SoR.</td><td><ul><li>Submit RFC.</li><li>Provide supporting rationale and relevant practical experience.</li><li>Contribute to the analysis and processing of submitted RFCs.</li></ul></td></tr><tr><td>Change manager</td><td>Role within the governance body responsible for overseeing and ensuring the execution of the change management process.</td><td><ul><li>Register and classify submitted RFCs.</li><li>Keep submitters informed of the progress of RFC processing.</li><li>Assign RFCs to the relevant subject matter experts for analysis and processing.</li><li>Gather feedback on change proposals from relevant Stakeholder review groups.</li><li>Finalise change proposals for incorporation into the Work in Progress (WIP) version of the SoR.</li></ul></td></tr><tr><td>Expert</td><td>Subject matter expert within the governance body, responsible for processing RFCs and ensuring the quality and consistency of the relevant SoR content.</td><td><ul><li>Analyse assigned RFCs.</li><li>Provide substantiated recommendations for approving or rejecting RFCs.</li><li>Draft change proposals.</li><li>Provide subject matter expertise and advice to the Change manager and Release manager.</li></ul></td></tr><tr><td>Release manager</td><td>Role within the governance body responsible for overseeing and ensuring of the release management process.</td><td><ul><li>Incorporate approved changes into the Work in Progress (WIP) version of the SoR.</li><li>Bundle approved changes into release candidates.</li><li>Collect and consolidate feedback from relevant Stakeholder review groups.</li><li>Coordinate release preparation and finalisation.</li><li>Publish approved releases.</li><li>Maintain the online publication of the SoR.</li><li>Communicate release updates and relevant information to stakeholders.</li></ul></td></tr><tr><td>Governance board</td><td>Steering committee within the governance body accountable for governance, conflict resolution, and final approval.</td><td><ul><li>Approves minor and major releases.</li><li>Ensure that feedback from stakeholder consultations has been adequately addressed.</li><li>Establish and decide on governance principles and operating rules.</li><li>Resolve substantive disputes concerning change proposals or release candidates.</li></ul></td></tr><tr><td>Stakeholder review group</td><td>A group of Educators and/or Vendors responsible for providing feedback and advice on change proposals or release candidates.</td><td><ul><li>Participate in change proposal consultation.</li><li>Participate in release candidate consultation.</li><li>Support in continuous improvement of the SoR.</li></ul></td></tr></tbody></table>

</details>

{% hint style="warning" icon="star" %}
**DUTCH governance**

Within the DUTCH programme, the roles and responsibilities are assigned as follows:

* **Call participants:** are allowed to submit a RFC in the role of _Submitter_.
* **Working committee:** its members fulfil the role of subject matter _Expert_.
* **Architect:** fulfils the roles of _Change Manager_ and _Release Manager_, overseeing the change management process and coordinating the preparation and publication of SoR releases.
* **DUTCH Board:** fulfils the role of _Governance board_, ensuring appropriate governance, resolve substantive disputes and approve releases.
  * **Workstream Lead:** has the day-to-day mandate to govern the SoR.
  * **Dutch Advisory Board:** provide independent and expert advice to the DUTCH Board.
* **Tech Forum, Training Network, and Dutch Call participants:** fulfil the role of _Stakeholder review group_, providing feedback on change proposals and release candidates.
{% endhint %}

### Change management

The change management process ensures that all submitted RFCs are assessed consistently, handled transparently and efficiently, and appropriately prepared for inclusion in upcoming release candidates.

#### RFC categories

The process distinguishes between different categories of RFCs to ensure that each is subject to an appropriate level of review. Urgent critical changes and trivial editorial improvements can be processed swiftly, while more substantial minor and major changes undergo thorough analysis and the necessary stakeholder reviews.

<table><thead><tr><th width="117.1953125">Category</th><th width="431.55859375">Description</th><th>Examples</th></tr></thead><tbody><tr><td><code>trivial</code></td><td>A low impact change that does not alter the meaning, intent or requirement of the SoR.</td><td>Editorial improvement</td></tr><tr><td><code>minor</code></td><td>A change that modifies existing or introduces new requirements that has no impact on existing implementations.</td><td>New SHOULD extension<br>New ENUM metadata values</td></tr><tr><td><code>major</code></td><td>A change that modifies existing or introduces new requirements in a way that may break compatibility with existing implementations.</td><td>New LTI or xAPI version<br></td></tr><tr><td><code>critical</code></td><td>An urgent change required to correct an error, consistency, or omission that could result in misinterpretation or hinder practical implementation of the SoR.</td><td>XR device handover nog working without change.</td></tr></tbody></table>

#### Process flow

The diagram below displays the change management process.

```mermaid
flowchart LR
    Start@{ shape: start } --> submit@{ shape: fr-rect, label: "Submit" } --> |RFC Form| rfc@{ shape: tag-doc, label: Request for Change}
    rfc --> classify@{ shape: diam, label: "Classify" }
    classify -->|Trivial| modify@{ shape: fr-rect, label: "Modify"} --> update@{ shape: dbl-circ, label: "SoR<br>correction"}
    classify -->|Critical| process@{ shape: fr-rect, label: "Process"}
    classify -->|Minor or major| analysis@{ shape: fr-rect, label: "Analyse"} --> approval@{ shape: diam, label: "Process?" }
    approval --> |approved| process
    approval --> |rejected| rejected@{ shape: dbl-circ, label: "RFC<br>rejected"}
    process --> CP@{ shape: tag-doc, label: "Change proposal"} --> review@{ shape: fr-rect, label: "Review"} --> AC@{ shape: tag-doc, label: "Approved change"}
    AC --> |critical| pr@{ shape: dbl-circ, label: "Patch<br>release"}
    AC --> |Minor or Major| rc@{ shape: dbl-circ, label: "Release<br>candidate"}
```

The Submitter submits the RFC via the RFC form. The RFC must contain:

* a description of the proposed change;
* the rationale for the change;
* the affected sections and requirements of the SoR;
* supporting practical evidence;
* contact details of the submitter.

Upon receipt, the RFC is registered and assigned a unique RFC identifier to enable full traceability throughout its lifecycle. All RFCs are published on the SoR change requests project in Github:

{% embed url="https://github.com/orgs/Stichting-DUTCH/projects/2" %}

The Change manger perofrms an initial completeness check and classifies the RFC according to the above RFC categories. Based on its classification a RFC is being processed:

* RFCs classified as `trivial` lead to a modification in the SoR.
* RFCs classified as `critical` follow a _fast track_ and are being processed immediately leading eventually to a Patch release.
* RFCs classified as `minor` or `major` follow the regular process. They are analysed by experts. Based on the outcome of the analysis the RFC is either processed or rejected.

All RFCs that are processed lead to a Change proposal drafted by the Expert. This Change proposal is send for review to the Submitter and if relevant to Stakeholder review groups. After incorporating all the feedback into the final version of the Change proposal the RFC is ready for release.

The Change manager keeps Submitters informed of the progress of RFC processing.&#x20;

### Release management

The release management process ensures that all approved changes are incorporated into the Work in Progress (WIP) of the SoR and subsequently published as part of a formal release. It establishes a consistent and transparant approach to preparing, consulting on, and approving release candidates and publishing releases. This enables stakeholders to rely on stable, traceable versions of the SoR while supporting its continuous improvement.

#### Version and publication policy

The SoR follows a structured versioning and publication policy to ensure that stakeholders can consistently identify, reference, and apply the relevant version of the specification. The policy distinguishes between development releases and official production releases, providing transparency on version status, availability, and publication history:

* **Development releases:** until the first official production release (version 1.0.0), the SoR uses a simple incremental version numbering approach (v0.1, v0.2, etc.).
* **Production releases:** from version 1.0.0 onwards, the SoR adopts [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) to provide a clear indication of the significance of changes between releases. The version number follows the format MAJOR.MINOR.PATCH. To provide predictability for stakeholders while allowing the SoR to evolve, production releases follow a predefined cadence:
  * **Minor** production releases are published no more than once per quarter.
  * **Major** production releases are published no more than once per calendar year.

The SoR is published on this Gitbook environment with access to:

* The latests **Final Recommended (FR)** version.
* The **Release Candidate (RC)** version.
* The previous final recommended version.
* The WIP version, containing approved changes that have not yet been included in a RC or FR version.

This approach allows stakeholders to track upcoming developments while continuing to reference stable published releases for procurement and implementation purposes.

{% hint style="info" %}
**NOTE: Archive**

To ensure long-term traceability, a PDF version of every published release is retained in the official [Release notes](release-notes.md) archive. The archive enables stakeholders to reference historical versions, reconstruct procurement decisions made against a specific version, audit changes over time and maintain long-term evidence of the published specification.
{% endhint %}

Each published release includes [Release notes](release-notes.md) documenting the substantive changes introduced in that version. The Release notes:

* provides a summary of changes per released version;
* identifies added, modified and removed requirements;
* highlights significant governance or structural modifications; and
* supports stakeholder understanding of the impact of a release.

The Release notes serves as the authoritative record of functional and substantive evolution of the SoR over time.

{% hint style="info" %}
**NOTE: Trivial changes are not referenced in the release notes**

Minor editorial corrections, formatting updates and other trivial clarifications may be implemented without detailed inclusion in the Release notes where they do not affect the interpretation or application of the SoR.&#x20;
{% endhint %}

#### Process flow

The diagram below displays the release management process.

```mermaid
flowchart LR
    Start@{ shape: start } --> AC@{ shape: tag-doc, label: "Approved change"}
    AC --> assemble@{ shape: fr-rect, label: "Assemble" }
    assemble --> RC@{ shape: tag-doc, label: "Release candidate"}
    RC --> review@{ shape: fr-rect, label: "Review"}
    review --> finalise@{ shape: fr-rect, label: "Finalise"}
    finalise --> approval@{ shape: fr-rect, label: "Approve"}
    approval --> publish@{ shape: fr-rect, label: "Publish"}
    publish --> FR@{ shape: tag-doc, label: "Final recommended"}
    FR --> stop@{ shape: fr-circ }
    
```

The Release manager is responsible for this process and starts with assembling the Release candidate by selecting, reviewing, and incorporating Approved changes.

The Release candidate is send to Stakeholder review groups for feedback. The purpose of consultatation is:

* identify unintended consequences;
* verify practical applicability;
* confirm alignment with market and sector needs; and
* collect implementation feedback.

Where significant concerns are raised, the Release Candidate may be revised before final approval. The Change Manager and relevant subject matter Experts are consulted to ensure that the required changes are appropriately addressed.

The Release Manager then finalises the Release Candidate and submits it to the Governance Board for approval. The Governance Board verifies that the change and release process has been followed correctly, that stakeholder feedback has been adequately considered, and that all necessary consultations have taken place. Upon approval, the Release Candidate is authorised for publication as the next Final Recommended Version.

The Release Manager subsequently publishes the approved Final Recommended Version, together with the corresponding release notes.
