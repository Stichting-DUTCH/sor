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

# Requirements

This appendix lists all requirements of the SoR per chapter and page.
Each label links to the section that holds the requirement.

{% hint style="info" %}
This page is generated from the requirement pages after every change on `main`.
Do not edit it here: change the requirement on its own page instead.
{% endhint %}

* [Curriculum](#curriculum)
  * [Curriculum alignment](#curriculum-alignment) (12)
  * [Simulation module design](#simulation-module-design) (22)
  * [Learning analytics](#learning-analytics) (10)
  * [Assessment](#assessment) (9)
* [Learning operations](#learning-operations)
  * [Implementation](#implementation) (32)
  * [Qualified employees](#qualified-employees) (7)
  * [Training facilities](#training-facilities) (22)
  * [Support services](#support-services) (5)
* [User experience (UX)](#user-experience-ux)
  * [Tutorials and cues](#tutorials-and-cues) (3)
  * [Locomotion](#locomotion) (13)
  * [Accessibility](#accessibility) (31)
* [Digital ecosystem](#digital-ecosystem)
  * [Thin Common Cartridge](#thin-common-cartridge) (4)
  * [Learning Tools Interoperability (LTI)](#learning-tools-interoperability-lti) (11)
  * [Experience API (xAPI)](#experience-api-xapi) (8)
  * [XR device handover](#xr-device-handover) (1)

## Curriculum

### Curriculum alignment

| Label | Requirement |
| --- | --- |
| [`CUR-CA-0010`](../requirements/curriculum/curriculum-alignment.md#step-1.-learning-objectives) | An Educator **MUST** determine the learning objectives of each simulation-based learning activity, derived from the learning objectives of the course. |
| [`CUR-CA-0020`](../requirements/curriculum/curriculum-alignment.md#step-1.-learning-objectives) | An Educator **SHOULD** relate each simulation-based learning activity to the EPA activities or cross-EPA learning activities it addresses. |
| [`CUR-CA-0030`](../requirements/curriculum/curriculum-alignment.md#step-1.-learning-objectives) | An Educator **SHOULD** determine the performance objectives and performance criteria it expects Learners to achieve before selecting a simulation module. |
| [`CUR-CA-0040`](../requirements/curriculum/curriculum-alignment.md#step-2.-assessment-approach) | An Educator **SHOULD** determine which performance objectives are assessed in a simulation-based learning activity and whether its learning results are used formative or summative. |
| [`CUR-CA-0050`](../requirements/curriculum/curriculum-alignment.md#selecting-simulation-tasks) | An Educator **SHOULD** choose the simulation modality and fidelity of each simulation-based learning activity based on its performance objectives. |
| [`CUR-CA-0060`](../requirements/curriculum/curriculum-alignment.md#selecting-simulation-tasks) | An Educator **SHOULD** choose the scenario and its scenario variables for each simulation-based learning activity based on the performance objectives, the entry level of the Learners and the intended complexity level. |
| [`CUR-CA-0070`](../requirements/curriculum/curriculum-alignment.md#selecting-simulation-tasks) | An Educator **SHOULD** determine the scaffolding level at which Learners perform each simulation task. |
| [`CUR-CA-0080`](../requirements/curriculum/curriculum-alignment.md#connection-with-theory) | An Educator **SHOULD** determine how each simulation-based learning activity connects to the theory offered in the course, including the prior knowledge Learners need at the start. |
| [`CUR-CA-0090`](../requirements/curriculum/curriculum-alignment.md#connection-with-theory) | An Educator **SHOULD** include prebriefing and debriefing in each simulation-based learning activity. |
| [`CUR-CA-0100`](../requirements/curriculum/curriculum-alignment.md#positioning-in-the-learning-pathway) | An Educator **SHOULD** determine the sequence of simulation-based learning activities in the learning pathway, based on their complexity level and scaffolding level. |
| [`CUR-CA-0110`](../requirements/curriculum/curriculum-alignment.md#connection-with-the-workplace) | An Educator **SHOULD** make visible which performance objectives a Learner has practised in simulation, for example through the portfolio of the Learner. |
| [`CUR-CA-0120`](../requirements/curriculum/curriculum-alignment.md#step-4.-evaluation-and-improvement) | An Educator **SHOULD** evaluate whether each simulation-based learning activity contributes to the learning objectives of the course. |

### Simulation module design

| Label | Requirement |
| --- | --- |
| [`CUR-SMD-0010`](../requirements/curriculum/simulation-module-design.md#alignment-with-the-curriculum-framework) | A Vendor **MUST** state the EPA activities or cross-EPA learning activities that each simulation module addresses. |
| [`CUR-SMD-0020`](../requirements/curriculum/simulation-module-design.md#alignment-with-the-curriculum-framework) | A Vendor **SHOULD** state the performance objectives of each whole-task practice and each part-task practice as observable behaviour of the Learner. |
| [`CUR-SMD-0030`](../requirements/curriculum/simulation-module-design.md#simulation-module-and-script) | A Vendor **MUST** provide for each simulation module a guide for the Simulation trainer that describes the performance criteria of each simulation task. |
| [`CUR-SMD-0040`](../requirements/curriculum/simulation-module-design.md#simulation-module-and-script) | A Vendor **SHOULD** describe in the guide for the Simulation trainer the information needed to prepare, guide and debrief each simulation task. |
| [`CUR-SMD-0050`](../requirements/curriculum/simulation-module-design.md#simulation-tasks) | A Vendor **MUST** record the time a Learner takes to complete each whole-task practice and each part-task practice that has a time standard, in a desktop or XR simulation module. |
| [`CUR-SMD-0060`](../requirements/curriculum/simulation-module-design.md#scaffolding) | A Vendor **SHOULD** enable the Simulation trainer to set the scaffolding level of a simulation task per Learner. |
| [`CUR-SMD-0070`](../requirements/curriculum/simulation-module-design.md#scaffolding) | A Vendor **SHOULD** provide cues in line with the scaffolding level of the simulation task. |
| [`CUR-SMD-0080`](../requirements/curriculum/simulation-module-design.md#scenario) | A Vendor **SHOULD** make the course of a scenario depend on the actions and decisions of the Learner. |
| [`CUR-SMD-0090`](../requirements/curriculum/simulation-module-design.md#scenario) | A Vendor **SHOULD** offer multiple scenarios for the same performance objective that vary in patient characteristics or context. |
| [`CUR-SMD-0100`](../requirements/curriculum/simulation-module-design.md#scenario) | A Vendor **SHOULD** enable the Simulation trainer to assign the roles in a simulation module performed by multiple Learners, including observing roles. |
| [`CUR-SMD-0110`](../requirements/curriculum/simulation-module-design.md#progression-and-flexible-routes) | A Vendor **SHOULD NOT** restrict access to a simulation task based on the completion of other simulation tasks, unless the Educator sets this restriction in the simulation module. |
| [`CUR-SMD-0120`](../requirements/curriculum/simulation-module-design.md#progression-and-flexible-routes) | A Vendor **SHOULD** enable the Learner to choose the next simulation task, unless the Educator restricts this choice in the simulation module. |
| [`CUR-SMD-0130`](../requirements/curriculum/simulation-module-design.md#connection-with-the-workplace) | A Vendor **SHOULD** describe for each whole-task practice the aspects in which the simulation differs from the workplace, such as equipment, team composition, time pressure or the responses of the patient. |
| [`CUR-SMD-0140`](../requirements/curriculum/simulation-module-design.md#prebriefing-and-debriefing) | A Vendor **MUST** provide the Learner with the performance objectives and performance criteria of each whole-task practice and each part-task practice before the Learner starts it, within the simulation or in preparatory material. |
| [`CUR-SMD-0150`](../requirements/curriculum/simulation-module-design.md#prebriefing-and-debriefing) | A Vendor **SHOULD** provide reflection prompts for the Learner after completion of a simulation module intended for SimZone 0. |
| [`CUR-SMD-0160`](../requirements/curriculum/simulation-module-design.md#feedback) | A Vendor **MUST** provide the Learner with feedback related to the performance criteria of each whole-task practice and each part-task practice in a simulation module intended for SimZone 0. |
| [`CUR-SMD-0170`](../requirements/curriculum/simulation-module-design.md#feedback) | A Vendor **SHOULD** enable the Simulation trainer to record feedback on a simulation task as part of the learning record. |
| [`CUR-SMD-0180`](../requirements/curriculum/simulation-module-design.md#cognitive-load) | A Vendor **SHOULD** leave out details that do not serve the performance objective, unless they are part of the simulation task by design. |
| [`CUR-SMD-0190`](../requirements/curriculum/simulation-module-design.md#cognitive-load) | A Vendor **SHOULD** present information that belongs together close together, in place and in time. |
| [`CUR-SMD-0200`](../requirements/curriculum/simulation-module-design.md#cognitive-load) | A Vendor **SHOULD** use signalling to direct the attention of the Learner to task-relevant elements, in line with the scaffolding level of the simulation task. |
| [`CUR-SMD-0210`](../requirements/curriculum/simulation-module-design.md#cognitive-load) | A Vendor **SHOULD** divide complex simulation tasks into segments. |
| [`CUR-SMD-0220`](../requirements/curriculum/simulation-module-design.md#version-and-quality) | A Vendor **MUST** inform the Educator of each new version of a simulation module and of the changes in its content. |

### Learning analytics

| Label | Requirement |
| --- | --- |
| [`CUR-LA-0010`](../requirements/curriculum/learning-analytics.md#purpose-of-learning-analytics) | An Educator **SHOULD** determine for which purposes learning record data of a simulation-based learning experience is used: feedback to the Learner, monitoring progress, assessment and/or evaluation. |
| [`CUR-LA-0020`](../requirements/curriculum/learning-analytics.md#generate-progress-and-result-statements-about-activities) | A Simulation module **SHOULD** generate progress statements about simulation modules and simulation tasks. |
| [`CUR-LA-0030`](../requirements/curriculum/learning-analytics.md#generate-progress-and-result-statements-about-activities) | A Simulation module **SHOULD** generate result statements at the level of performance objectives for part-task practice. |
| [`CUR-LA-0040`](../requirements/curriculum/learning-analytics.md#generate-progress-and-result-statements-about-activities) | A Simulation module **SHOULD** generate result statements at the level of performance objectives and key decision moments for whole-task practice. |
| [`CUR-LA-0050`](../requirements/curriculum/learning-analytics.md#generate-progress-and-result-statements-about-activities) | A Simulation module **SHOULD** include in the context of each result statement the complexity level and the scaffolding level at which the Learner performed the simulation task, whether the task ran as practice or as assessment where the Educator has set this, the version of the simulation module, and, for simulation modules performed by multiple Learners, the role of the Learner. |
| [`CUR-LA-0060`](../requirements/curriculum/learning-analytics.md#generate-progress-and-result-statements-about-activities) | A Simulation module **MUST NOT** include in a statement a judgement on the competence of the Learner or on a level of supervision. |
| [`CUR-LA-0070`](../requirements/curriculum/learning-analytics.md#generate-feedback-statements-about-learners) | A Simulation module **SHOULD** generate feedback statements for the given feedback by the Simulation trainer. |
| [`CUR-LA-0080`](../requirements/curriculum/learning-analytics.md#generate-feedback-statements-about-learners) | A Simulation module **MAY** include in a feedback statement the simulation task to which the feedback relates, when the feedback is given on a specific simulation task. |
| [`CUR-LA-0090`](../requirements/curriculum/learning-analytics.md#generate-feedback-statements-about-learners) | A Simulation module that provides an observation instrument **SHOULD** generate statements for the observations of the Assessor, related to the performance objectives of the simulation task. |
| [`CUR-LA-0100`](../requirements/curriculum/learning-analytics.md#access-to-learning-record-data) | Both Parties **SHOULD** enable a Learner to view and export their own learning record data. |

### Assessment

| Label | Requirement |
| --- | --- |
| [`CUR-AS-0010`](../requirements/curriculum/assessment.md#responsibility-for-decisions) | An Educator **SHOULD** align the use of simulation results in its assessment with the performance objectives and performance criteria of the simulation-based learning activity. |
| [`CUR-AS-0020`](../requirements/curriculum/assessment.md#responsibility-for-decisions) | A Vendor **MUST NOT** present the learning result of a simulation module as a decision on the competence of a Learner or on a level of supervision. |
| [`CUR-AS-0030`](../requirements/curriculum/assessment.md#validity-and-transparency-of-measurement) | A Vendor **MUST** describe how the learning result of a simulation module is derived from the learning record data. |
| [`CUR-AS-0040`](../requirements/curriculum/assessment.md#validity-and-transparency-of-measurement) | A Vendor **SHOULD** enable the Educator to set the threshold for the learning result. |
| [`CUR-AS-0050`](../requirements/curriculum/assessment.md#validity-and-transparency-of-measurement) | A Vendor **SHOULD** show the Learner whether a simulation task runs as practice or as assessment. |
| [`CUR-AS-0060`](../requirements/curriculum/assessment.md#observing-a-simulation-based-learning-task) | A Vendor **SHOULD** enable the Educator to run a simulation task at the scaffolding level unsupported. |
| [`CUR-AS-0070`](../requirements/curriculum/assessment.md#observing-a-simulation-based-learning-task) | A Vendor **SHOULD** enable the Educator to fix the scenario variables of a simulation activity, so that all Learners perform the same variant. |
| [`CUR-AS-0080`](../requirements/curriculum/assessment.md#observing-a-simulation-based-learning-task) | A Vendor **SHOULD** provide an observation instrument for the Assessor, related to the performance criteria that are assessed by observation of a person. |
| [`CUR-AS-0090`](../requirements/curriculum/assessment.md#observing-a-simulation-based-learning-task) | A Vendor **SHOULD** retain the learning record data underlying a learning result, so that the Learner and the Assessor can review it. |

## Learning operations

### Implementation

| Label | Requirement |
| --- | --- |
| [`OPS-IMP-0010`](../requirements/learning-operations/implementation.md#vision-on-simulation-based-learning) | An Educator **SHOULD** define and communicate a vision for simulation-based learning, including its objectives, target audiences and intended outcomes. |
| [`OPS-IMP-0020`](../requirements/learning-operations/implementation.md#vision-on-simulation-based-learning) | An Educator **SHOULD** ensure that the vision is aligned with the organisation's strategic and educational priorities. |
| [`OPS-IMP-0030`](../requirements/learning-operations/implementation.md#vision-on-simulation-based-learning) | A Vendor **MAY** provide expertise and advice to support the Educator in translating its vision into a feasible and scalable simulation-based learning programme. |
| [`OPS-IMP-0040`](../requirements/learning-operations/implementation.md#implementation-approach) | An Educator **MUST** define an implementation plan, including priorities, scope, milestones, timelines, governance, business case, and success criteria. |
| [`OPS-IMP-0050`](../requirements/learning-operations/implementation.md#implementation-approach) | An Educator **SHOULD** include in the implementation plan the alignment of simulation-based learning activities with its curriculum (see [Curriculum alignment](../requirements/curriculum/curriculum-alignment.md)) and the qualification of Simulation trainers (see Qualified employees). |
| [`OPS-IMP-0060`](../requirements/learning-operations/implementation.md#implementation-approach) | An Educator **SHOULD** adopt a phased implementation approach, starting with pilots where appropriate, followed by evaluation and wider rollout. |
| [`OPS-IMP-0070`](../requirements/learning-operations/implementation.md#implementation-approach) | A Vendor **MUST** provide a structured implementation methodology, including activities, deliverables, dependencies and required resources. |
| [`OPS-IMP-0080`](../requirements/learning-operations/implementation.md#implementation-approach) | A Vendor **MUST** support the Educator throughout the implementation process and provide timely guidance on risks, dependencies and potential barriers. |
| [`OPS-IMP-0090`](../requirements/learning-operations/implementation.md#implementation-approach) | A Vendor **MAY** provide proven implementation practices and lessons learned from comparable implementations. |
| [`OPS-IMP-0100`](../requirements/learning-operations/implementation.md#implementation-capacity) | An Educator **MUST** appoint an implementation lead and establish clear governance, roles and responsibilities. |
| [`OPS-IMP-0110`](../requirements/learning-operations/implementation.md#implementation-capacity) | An Educator **MUST** allocate sufficient internal resources (and protected time) and expertise to support implementation, including project management, technical support, and educational expertise. |
| [`OPS-IMP-0120`](../requirements/learning-operations/implementation.md#implementation-capacity) | A Vendor **MUST** provide sufficient implementation capacity, including project management, technical expertise and access to relevant specialists. |
| [`OPS-IMP-0130`](../requirements/learning-operations/implementation.md#implementation-capacity) | A Vendor **MUST** provide appropriate training, onboarding and knowledge transfer to enable the Educator to independently manage and operate the solution. |
| [`OPS-IMP-0140`](../requirements/learning-operations/implementation.md#implementation-capacity) | Both parties **SHOULD** ensure continuity of key personnel throughout the implementation. |
| [`OPS-IMP-0150`](../requirements/learning-operations/implementation.md#change-management) | An Educator **MUST** establish a change management approach that supports the adoption of simulation-based learning. |
| [`OPS-IMP-0160`](../requirements/learning-operations/implementation.md#change-management) | An Educator **SHOULD** identify and engage relevant stakeholders, including department managers, Supervisors, Workplace instructors, Simulation trainers, Learning process coordinators, and Learners. |
| [`OPS-IMP-0170`](../requirements/learning-operations/implementation.md#change-management) | An Educator **MAY** appoint simulation ambassadors or champions to promote adoption within departments and teams. |
| [`OPS-IMP-0180`](../requirements/learning-operations/implementation.md#change-management) | A Vendor **MUST** provide appropriate communication and onboarding materials to support the introduction of simulation modules. |
| [`OPS-IMP-0190`](../requirements/learning-operations/implementation.md#technical-integration) | An Educator **MUST** lead, coordinate and manage all technical integration activities, including the involvement of internal IT teams and other relevant technology providers. |
| [`OPS-IMP-0200`](../requirements/learning-operations/implementation.md#technical-integration) | An Educator **MUST** ensure that the necessary internal technical resources and expertise are available to execute and manage the integration. |
| [`OPS-IMP-0210`](../requirements/learning-operations/implementation.md#technical-integration) | A Vendor **MUST** provide complete and up-to-date technical documentation, including API specifications, interface requirements, data models and relevant integration guidelines. |
| [`OPS-IMP-0220`](../requirements/learning-operations/implementation.md#technical-integration) | A Vendor **MUST** provide timely technical expertise and cooperation to support the Educator and its designated integration partners. |
| [`OPS-IMP-0230`](../requirements/learning-operations/implementation.md#technical-integration) | A Vendor **MUST** notify the Educator of any technical limitations, dependencies or deviations from the specified requirements that may affect integration. |
| [`OPS-IMP-0240`](../requirements/learning-operations/implementation.md#technical-integration) | A Vendor **MUST** support technical testing, validation and troubleshooting in collaboration with the Educator and its integration partners. |
| [`OPS-IMP-0250`](../requirements/learning-operations/implementation.md#contract-management) | An Educator **MUST** appoint a contract owner responsible for monitoring contractual performance and managing the relationship with the Vendor. |
| [`OPS-IMP-0260`](../requirements/learning-operations/implementation.md#contract-management) | Both parties **MUST** establish a governance and review structure to monitor progress, address issues, identify opportunities for improvement, and manage changes. |
| [`OPS-IMP-0270`](../requirements/learning-operations/implementation.md#contract-management) | An Educator **MUST** define exit requirements, including responsibilities, timelines, data retention needs and technical decommissioning activities. |
| [`OPS-IMP-0280`](../requirements/learning-operations/implementation.md#contract-management) | An Educator **MUST** ensure that technical integrations, interfaces and access rights are appropriately decommissioned following termination. |
| [`OPS-IMP-0290`](../requirements/learning-operations/implementation.md#contract-management) | An Educator **MUST** verify that all agreed data, content and documentation have been successfully transferred or retrieved before confirming completion of the exit process. |
| [`OPS-IMP-0300`](../requirements/learning-operations/implementation.md#contract-management) | A Vendor **MUST** ensure that the Educator can retrieve and export all relevant data, including learning records and learning results. |
| [`OPS-IMP-0310`](../requirements/learning-operations/implementation.md#contract-management) | A Vendor **MUST** cooperate with the Educator to facilitate the transition, including data transfer, migration support and disconnection of technical integrations and interfaces. |
| [`OPS-IMP-0320`](../requirements/learning-operations/implementation.md#contract-management) | Both parties **MUST** agree on exit procedures, associated costs and responsibilities as part of the contractual agreement. |

### Qualified employees

| Label | Requirement |
| --- | --- |
| [`OPS-EMP-0010`](../requirements/learning-operations/qualified-employees.md#roles-for-simulation-based-learning-experiences) | An Educator **MUST** ensure that qualified employees fulfil the required roles for their simulation-based learning experiences. |
| [`OPS-EMP-0020`](../requirements/learning-operations/qualified-employees.md#roles-for-simulation-based-learning-experiences) | An Educator **SHOULD** organise qualified employees in the role of Learning process coordinator to support Learners in their learning pathways. |
| [`OPS-EMP-0030`](../requirements/learning-operations/qualified-employees.md#competencies-for-simulation-trainers) | An Educator **MUST** ensure Simulation trainers are qualified to guide simulation-based learning experiences. |
| [`OPS-EMP-0040`](../requirements/learning-operations/qualified-employees.md#experiences-that-provoke-strong-emotional-responses) | A Simulation trainer **MUST** offer a Learner the possibility to exit any immersive experience in a controlled manner. |
| [`OPS-EMP-0050`](../requirements/learning-operations/qualified-employees.md#experiences-that-provoke-strong-emotional-responses) | A Simulation trainer **SHOULD** provide prebriefing and a facilitated debriefing for simulation-based learning experiences that may provoke strong emotional responses. |
| [`OPS-EMP-0060`](../requirements/learning-operations/qualified-employees.md#experiences-that-provoke-strong-emotional-responses) | A Simulation trainer **SHOULD** log adverse events (e.g. simulator sickness and strong emotional responses) experienced by Learners. |
| [`OPS-EMP-0070`](../requirements/learning-operations/qualified-employees.md#experiences-that-provoke-strong-emotional-responses) | An Educator **SHOULD** inform the Vendor in case of adverse events. |

### Training facilities

| Label | Requirement |
| --- | --- |
| [`OPS-TF-0010`](../requirements/learning-operations/training-facilities.md) | An XR simulation module **MUST** run smoothly under the specified conditions for the physical room, network connectivity, and the computer or XR devices with a latency of < 20 ms and no tracking drift. |
| [`OPS-TF-0020`](../requirements/learning-operations/training-facilities.md#physical-rooms) | An Educator **MUST** provide a safe, dedicated, and prepared room: |
| [`OPS-TF-0030`](../requirements/learning-operations/training-facilities.md#physical-rooms) | A Room **MUST** include a dedicated physical playground area. |
| [`OPS-TF-0040`](../requirements/learning-operations/training-facilities.md#physical-rooms) | A Room **MUST** have a tracking floor within the physical playground with a:<br>• High-contrast pattern (e.g. Voronoi or Cyber Camo);<br>• Matte finish to prevent reflections; and,<br>• Tactile texture around the boundaries (e.g. from tracking floor to rubber mat) to provide Learners with a physical warning that they are entering the buffer zone. |
| [`OPS-TF-0050`](../requirements/learning-operations/training-facilities.md#physical-rooms) | A Room **MUST** include a buffer zone (free from walls, furniture, or spectators) around the physical playground area. |
| [`OPS-TF-0060`](../requirements/learning-operations/training-facilities.md#physical-rooms) | A Room **MUST NOT** have direct sunlight. Sunlight contains infrared radiation that interferes with the tracking sensors. |
| [`OPS-TF-0070`](../requirements/learning-operations/training-facilities.md#physical-rooms) | A Room **MUST NOT** have reflections. Mirrors and large glass walls have to be covered or fitted with matte film. |
| [`OPS-TF-0080`](../requirements/learning-operations/training-facilities.md#physical-rooms) | A Room **MUST** have climate control, including ventilation and adjustable temperature, to accommodate physically demanding simulations and prevent VR hardware from overheating. |
| [`OPS-TF-0090`](../requirements/learning-operations/training-facilities.md#physical-rooms) | A Room **MUST** have a physical playground area of the required size (small, medium, or large). |
| [`OPS-TF-0100`](../requirements/learning-operations/training-facilities.md#physical-rooms) | An XR simulation module **MUST** have a digital playground area of the required size (home, small, medium, or large). |
| [`OPS-TF-0110`](../requirements/learning-operations/training-facilities.md#network-connectivity) | An Educator **SHOULD** advise Learners to use a WiFi 6 router. |
| [`OPS-TF-0120`](../requirements/learning-operations/training-facilities.md#network-connectivity) | An Educator **SHOULD** use a dedicated WiFi 7 network. |
| [`OPS-TF-0130`](../requirements/learning-operations/training-facilities.md#network-connectivity) | An Educator **SHOULD** use 10GbE (10 Gigabit Ethernet) for PCVR to connect to the dedicated WiFi 7 network. |
| [`OPS-TF-0140`](../requirements/learning-operations/training-facilities.md#network-connectivity) | An Educator **SHOULD** use a dedicated WiFi 7 network, only accessible for VR and related devices. This can be done by MAC filtering or an own SSID. It SHOULD NOT be accessible to not related devices (e.g. laptops and phones). |
| [`OPS-TF-0150`](../requirements/learning-operations/training-facilities.md#network-connectivity) | An Educator **SHOULD** use 10GbE (10 Gigabit Ethernet) for PCVR to connect to the dedicated WiFi 7 network. |
| [`OPS-TF-0160`](../requirements/learning-operations/training-facilities.md#network-connectivity) | An Educator **SHOULD** mount access points at a minimum height of 2.5 metres, directly above or along the perimeter of the playground area, with a clear line of sight to the user. |
| [`OPS-TF-0170`](../requirements/learning-operations/training-facilities.md#devices) | An Educator **MUST** provide dedicated and clean XR devices. |
| [`OPS-TF-0180`](../requirements/learning-operations/training-facilities.md#devices) | An Educator **MUST** install all XR simulation modules and their required updates on XR devices. |
| [`OPS-TF-0190`](../requirements/learning-operations/training-facilities.md#devices) | An Educator **SHOULD** manage XR devices with an XR Device Management solution for XR devices. |
| [`OPS-TF-0200`](../requirements/learning-operations/training-facilities.md#devices) | An Educator **MUST** provide a dedicated computer that is not used for any other tasks during the simulation. |
| [`OPS-TF-0210`](../requirements/learning-operations/training-facilities.md#devices) | An Educator **MUST** provide a dedicated computer capable of running the simulation at 72 Hz or 90 Hz, depending on the XR device, without frame drops. |
| [`OPS-TF-0220`](../requirements/learning-operations/training-facilities.md#devices) | An Educator **MUST** provide the manikins or part-task trainers that the simulation-based learning activity requires. |

### Support services

| Label | Requirement |
| --- | --- |
| [`OPS-SS-0010`](../requirements/learning-operations/support-services.md#technical-support) | An Educator **MUST** ensure Technical support officers are available to provide and maintain the technical infrastructure for simulation-based learning experiences. |
| [`OPS-SS-0020`](../requirements/learning-operations/support-services.md#technical-support) | A Vendor **MUST** provide support when problems arise within the simulation modules. |
| [`OPS-SS-0030`](../requirements/learning-operations/support-services.md#educational-support) | An Educator **SHOULD** designate a contact person for educational support on simulation-based learning, such as an educational advisor or simulation coordinator. |
| [`OPS-SS-0040`](../requirements/learning-operations/support-services.md#educational-support) | An Educator **SHOULD** support Simulation trainers in selecting simulation tasks, setting the scaffolding level and using learning results. |
| [`OPS-SS-0050`](../requirements/learning-operations/support-services.md#educational-support) | A Vendor **SHOULD** provide support when questions arise about the educational use of its simulation modules. |

## User experience (UX)

### Tutorials and cues

| Label | Requirement |
| --- | --- |
| [`UX-TC-0010`](../requirements/user-experience-ux/tutorials-and-cues.md#tutorials) | A Vendor **MUST** have a tutorial explaining interaction affordances of a simulation module. |
| [`UX-TC-0020`](../requirements/user-experience-ux/tutorials-and-cues.md#cues) | A Simulation module **MUST** offer additional guidance during the session (e.g. via help menus, tool tips, or wrist-mounted VR help), unless the simulation task runs at the scaffolding level _Unsupported_. |
| [`UX-TC-0030`](../requirements/user-experience-ux/tutorials-and-cues.md#cues) | A Simulation module **SHOULD** include cues to guide a Learner. |

### Locomotion

| Label | Requirement |
| --- | --- |
| [`UX-LOC-0010`](../requirements/user-experience-ux/locomotion.md#sitting) | An XR simulation module **MUST** place all interactable elements within a comfortable frontal arc and reach distance. |
| [`UX-LOC-0020`](../requirements/user-experience-ux/locomotion.md#sitting) | An XR simulation module **SHOULD** take the seated height of the Learner into account when developing the environment to increase the sense of presence. |
| [`UX-LOC-0030`](../requirements/user-experience-ux/locomotion.md#sitting) | An XR simulation module **SHOULD** provide teleportation as the primary navigation method when movement through the scene is required. |
| [`UX-LOC-0040`](../requirements/user-experience-ux/locomotion.md#sitting) | An XR simulation module **SHOULD** provide visual indicators of the path or destination of a teleport in order to help mitigate disorientation. |
| [`UX-LOC-0050`](../requirements/user-experience-ux/locomotion.md#standing) | An XR simulation module **SHOULD** ensure the boundary or guardian system is correctly configured and the simulation accounts for minor positional drift without breaking interaction logic. |
| [`UX-LOC-0060`](../requirements/user-experience-ux/locomotion.md#standing) | An XR simulation module **SHOULD** limit standing simulation session duration and provide clearly signposted rest or pause points. |
| [`UX-LOC-0070`](../requirements/user-experience-ux/locomotion.md#standing) | An XR simulation module **SHOULD** offer a seated mode as fallback if the real-world situation being simulated normally involves standing (e.g. a clinical procedure at a bedside). |
| [`UX-LOC-0080`](../requirements/user-experience-ux/locomotion.md#standing) | An XR simulation module **SHOULD** adapt the virtual environment so that relevant objects and interaction targets are reachable and spatially coherent from a seated position. |
| [`UX-LOC-0090`](../requirements/user-experience-ux/locomotion.md#standing) | An XR simulation module **SHOULD** allow learners to adjust their virtual head height independently of the physical position so that seated learners interact at the same eye level as standing participants. |
| [`UX-LOC-0100`](../requirements/user-experience-ux/locomotion.md#walking) | An Educator **MUST** apply walking-based experiences within a safe dedicated room that matches one of the [physical room scales defined in Training facilities](../requirements/learning-operations/training-facilities.md#physical-rooms). |
| [`UX-LOC-0110`](../requirements/user-experience-ux/locomotion.md#walking) | A Vendor **MUST** clearly communicate minimum space requirements and design the virtual environment to work within one or multiple of the [physical room scales defined in Training facilities](../requirements/learning-operations/training-facilities.md#physical-rooms). |
| [`UX-LOC-0120`](../requirements/user-experience-ux/locomotion.md#walking) | An XR simulation module **SHOULD** avoid prompting sudden movements (jumps, rapid turns, backward steps) that increase the risk of collision or falls. |
| [`UX-LOC-0130`](../requirements/user-experience-ux/locomotion.md#walking) | An XR simulation module **SHOULD** offer a seated mode as fallback. |

### Accessibility

| Label | Requirement |
| --- | --- |
| [`UX-ACC-0010`](../requirements/user-experience-ux/accessibility.md#accessibility-adjustments-in-learning-and-assessment) | A Simulation module **MUST** enable the Educator to determine which accessibility adjustments are permitted when the simulation module is used for assessment. |
| [`UX-ACC-0020`](../requirements/user-experience-ux/accessibility.md#accessibility-adjustments-in-learning-and-assessment) | A Simulation module **SHOULD** record in the learning records which accessibility adjustments were active. |
| [`UX-ACC-0030`](../requirements/user-experience-ux/accessibility.md#hearing-impairments) | A Simulation module **MUST** provide synchronised captions for spoken content required to understand or complete the simulation, including dialogue with virtual patients |
| [`UX-ACC-0040`](../requirements/user-experience-ux/accessibility.md#hearing-impairments) | A Simulation module **MUST** describe meaningful non-speech sounds in the captions. |
| [`UX-ACC-0050`](../requirements/user-experience-ux/accessibility.md#hearing-impairments) | A Simulation module **MUST** provide visual alternatives for audio cues that convey essential information, such as alarms, notifications, or changes in a virtual patient’s condition, unless perceiving the audio cue is part of the performance objective. |
| [`UX-ACC-0060`](../requirements/user-experience-ux/accessibility.md#hearing-impairments) | A Simulation module **SHOULD** provide a transcript of spoken content and meaningful audio cues for Learners to review. |
| [`UX-ACC-0070`](../requirements/user-experience-ux/accessibility.md#hearing-impairments) | A Simulation module **SHOULD** allow Learners to adjust caption size and presentation without obscuring essential simulation content. |
| [`UX-ACC-0080`](../requirements/user-experience-ux/accessibility.md#visual-impairments) | A Simulation module **MUST** reinforce colour-coded information with shape, pattern, iconography, or text labels so that Learners with colour vision deficiency can distinguish all meaningful differences. |
| [`UX-ACC-0090`](../requirements/user-experience-ux/accessibility.md#visual-impairments) | A Simulation module **SHOULD** use a clear sans-serif typeface by default at a readable size for the target viewing distance and allow Learners to scale text size. |
| [`UX-ACC-0100`](../requirements/user-experience-ux/accessibility.md#visual-impairments) | A Simulation module **SHOULD** allow Learners to modify brightness, contrast, and UI scale within the experience. |
| [`UX-ACC-0110`](../requirements/user-experience-ux/accessibility.md#visual-impairments) | A Simulation module **SHOULD** offer options to reduce or disable background motion and non-essential animation for Learners with photosensitivity or visual processing differences. |
| [`UX-ACC-0120`](../requirements/user-experience-ux/accessibility.md#physical-limitations) | A Simulation module **SHOULD** enable one-handed interaction for all core tasks, including navigation, object manipulation, and menu access. |
| [`UX-ACC-0130`](../requirements/user-experience-ux/accessibility.md#physical-limitations) | An XR simulation module **SHOULD** allow control remapping, allowing Learners to reassign inputs to different buttons, triggers, or modalities to accommodate individual grip patterns, reduced dexterity, or assistive devices. |
| [`UX-ACC-0140`](../requirements/user-experience-ux/accessibility.md#physical-limitations) | An XR simulation module **SHOULD** offer alternative input modalities such as gaze-based selection, voice input, head-directed pointing. |
| [`UX-ACC-0150`](../requirements/user-experience-ux/accessibility.md#cognitive-and-language-limitations) | A Simulation module **SHOULD** use clear, concise language and consistent terminology. |
| [`UX-ACC-0160`](../requirements/user-experience-ux/accessibility.md#cognitive-and-language-limitations) | A Simulation module **SHOULD** present instructions in manageable steps. |
| [`UX-ACC-0170`](../requirements/user-experience-ux/accessibility.md#cognitive-and-language-limitations) | A Simulation module **SHOULD** explain unfamiliar terms and abbreviations, unless knowing them is part of the performance objective. |
| [`UX-ACC-0180`](../requirements/user-experience-ux/accessibility.md#cognitive-and-language-limitations) | A Simulation module **SHOULD** provide a text-to-speech option for written instructions and other essential text, with controls to pause, repeat, and adjust the reading speed. |
| [`UX-ACC-0190`](../requirements/user-experience-ux/accessibility.md#cognitive-and-language-limitations) | A Simulation module **SHOULD** allow Learners to control the pace of written information, including sufficient time to read and the ability to revisit instructions. |
| [`UX-ACC-0200`](../requirements/user-experience-ux/accessibility.md#cognitive-and-language-limitations) | A Simulation module **SHOULD** avoid time pressure where timing is not part of the performance criteria. |
| [`UX-ACC-0210`](../requirements/user-experience-ux/accessibility.md#cognitive-and-language-limitations) | A Simulation module **SHOULD** allow the Educator to extend or disable time limits. |
| [`UX-ACC-0220`](../requirements/user-experience-ux/accessibility.md#simulator-sickness) | A Vendor **MUST** design for a broad audience taking into account people with susceptibility for simulator sickness. |
| [`UX-ACC-0230`](../requirements/user-experience-ux/accessibility.md#simulator-sickness) | An XR simulation module **SHOULD** implement smooth scene transitions (for example fade to-and-from black) instead of hard cuts. |
| [`UX-ACC-0240`](../requirements/user-experience-ux/accessibility.md#simulator-sickness) | An XR simulation module **SHOULD** avoid freezing of the display in VR. Freezing causes a mismatch between visual and sensory information and can cause an acute destabilising effect. This may be particularly dangerous when standing. |
| [`UX-ACC-0250`](../requirements/user-experience-ux/accessibility.md#simulator-sickness) | An XR simulation module **SHOULD** minimise delay time. |
| [`UX-ACC-0260`](../requirements/user-experience-ux/accessibility.md#simulator-sickness) | An XR simulation module **SHOULD** avoid prompting large head movements in VR due to the mismatch between visual and sensory information. |
| [`UX-ACC-0270`](../requirements/user-experience-ux/accessibility.md#simulator-sickness) | An XR simulation module **SHOULD** apply visual vignetting\* during locomotion, as it reduces simulator sickness. |
| [`UX-ACC-0280`](../requirements/user-experience-ux/accessibility.md#simulator-sickness) | An XR simulation module **MAY** prevent NPC avatars, other players in the same virtual environment and moving objects from coming too close to the observer as this can trigger an avoidance response. |
| [`UX-ACC-0290`](../requirements/user-experience-ux/accessibility.md#simulator-sickness) | An XR simulation module **MAY** apply passthrough\*\* in MR. |
| [`UX-ACC-0300`](../requirements/user-experience-ux/accessibility.md#simulator-sickness) | An XR simulation module **MAY** prefer MR to VR as it provides real-time visual cues of the environment, where this serves the performance objectives of the simulation task. |
| [`UX-ACC-0310`](../requirements/user-experience-ux/accessibility.md#simulator-sickness) | An XR simulation module **MAY** prefer sitting to standing locomotion as it has fewer potential balance issues, where this serves the performance objectives of the simulation task. |

## Digital ecosystem

### Thin Common Cartridge

| Label | Requirement |
| --- | --- |
| [`ECO-TCC-0010`](../requirements/digital-ecosystem/thin-common-cartridge.md#register-and-update-simulation-module-metadata) | A Vendor **MUST** offer metadata about their simulation modules in a validated Thin Common Cartridge 1.3 XML format. |
| [`ECO-TCC-0020`](../requirements/digital-ecosystem/thin-common-cartridge.md#register-and-update-simulation-module-metadata) | A Vendor **MUST** include all simulation modules as [Learning Tools Interoperability (LTI) Content Type](https://www.imsglobal.org/cc/ccv1p3/imscc_Implementation-v1p3.html#toc-45). |
| [`ECO-TCC-0030`](../requirements/digital-ecosystem/thin-common-cartridge.md#register-and-update-simulation-module-metadata) | A Vendor **SHOULD** include all simulation tasks as [Learning Tools Interoperability (LTI) Content Type](https://www.imsglobal.org/cc/ccv1p3/imscc_Implementation-v1p3.html#toc-45). |
| [`ECO-TCC-0040`](../requirements/digital-ecosystem/thin-common-cartridge.md#import-simulation-module-metadata) | An Educator **MUST** ensure its applications are able to import Thin Common Cartridge 1.3 XML files to import simulation module metadata. |

### Learning Tools Interoperability (LTI)

| Label | Requirement |
| --- | --- |
| [`ECO-LTI-0010`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#initial-setup-between-educator-and-vendor) | An Educator **MUST** use an LMS certified for LTI 1.3. |
| [`ECO-LTI-0020`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#initial-setup-between-educator-and-vendor) | An Educator **SHOULD** use an LMS certified for LTI Deep Linking 2.0 (DL), and LTI Assignment & Grade Services 2.0 (AGS). |
| [`ECO-LTI-0030`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#initial-setup-between-educator-and-vendor) | An Educator **MUST** set up the LTI connection between LMS and Vendor. |
| [`ECO-LTI-0040`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#initial-setup-between-educator-and-vendor) | A Vendor **MUST** offer an LTI Admin UI enabling Technical support officers from Educator to set up an LTI connection with their LMS. |
| [`ECO-LTI-0050`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#deep-linking-to-simulation-modules-or-tasks) | A Vendor **SHOULD** offer simulation modules certified as Tool for LTI Deep Linking 2.0 (DL). |
| [`ECO-LTI-0060`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#launch-simulation-modules-or-simulation-tasks) | A Vendor **MUST** offer simulation modules certified as Tool for LTI 1.3. |
| [`ECO-LTI-0070`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#launch-simulation-modules-or-simulation-tasks) | An Educator **MUST** ensure its LMS sends the following message claims as part of the launch request:<br>• LTI mandatory [Message type claim](https://www.imsglobal.org/spec/lti/v1p3/#message-type-claim), [LTI Version claim](https://www.imsglobal.org/spec/lti/v1p3/#lti-version-claim), [LTI Deployment ID claim](https://www.imsglobal.org/spec/lti/v1p3/#lti-deployment-id-claim), [Target Link URI](https://www.imsglobal.org/spec/lti/v1p3/#target-link-uri), and [Resource link claim](https://www.imsglobal.org/spec/lti/v1p3/#resource-link-claim).<br>• LTI mandatory [User Identity claim](https://www.imsglobal.org/spec/lti/v1p3/#user-identity-claims) with only the `sub` attribute.<br>• LTI mandatory [Roles claim](https://www.imsglobal.org/spec/lti/v1p3/#roles-claim) supporting core roles from the [Role vocabularies](https://www.imsglobal.org/spec/lti/v1p3/#role-vocabularies).<br>• LTI optional [Context claim](https://www.imsglobal.org/spec/lti/v1p3/#context-claim) with `id` referring to the identifier of the registration of the Learner for the learning activity. |
| [`ECO-LTI-0080`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#post-and-view-learning-results) | A Vendor **SHOULD** offer simulation modules certified as Tool for LTI Assignment & Grade services 2.0. |
| [`ECO-LTI-0090`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#post-and-view-learning-results) | An Educator **SHOULD** ensure its LMS includes the Assignment and Grade service claim in the launch request. |
| [`ECO-LTI-0100`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#post-and-view-learning-results) | A Vendor **SHOULD** implement a caching mechanism to send learning results at a later moment when the XR simulation module is run in offline mode. |
| [`ECO-LTI-0110`](../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#post-and-view-learning-results) | A Vendor **MUST** offer a Report UI where Learners are able to view and download Learning results from a simulation-based learning experience. |

### Experience API (xAPI)

| Label | Requirement |
| --- | --- |
| [`ECO-XAPI-0010`](../requirements/digital-ecosystem/experience-api-xapi.md#initial-setup-between-educator-and-vendor) | An Educator **SHOULD** use a an LRS certified for xAPI 2.0. |
| [`ECO-XAPI-0020`](../requirements/digital-ecosystem/experience-api-xapi.md#initial-setup-between-educator-and-vendor) | An Educator **SHOULD** set up the xAPI Statement API connection between Educator and Vendor. |
| [`ECO-XAPI-0030`](../requirements/digital-ecosystem/experience-api-xapi.md#initial-setup-between-educator-and-vendor) | A Vendor **SHOULD** offer an xAPI Admin UI enabling Technical support officers from Educator to set up an xAPI Statement API connection with their LRS. |
| [`ECO-XAPI-0040`](../requirements/digital-ecosystem/experience-api-xapi.md#initial-setup-between-educator-and-vendor) | An Educator **SHOULD** share `endpoint_url`, `token_url`, and `scopes` out-of-band during the initial setup between Vendor and Educator. |
| [`ECO-XAPI-0050`](../requirements/digital-ecosystem/experience-api-xapi.md#initial-setup-between-educator-and-vendor) | An Educator **MAY** ensure its LMS includes the Analytics endpoint claim as a [Vendor specific extension claim](https://www.imsglobal.org/spec/lti/v1p3/#vendor-specific-extension-claims) in the launch request. |
| [`ECO-XAPI-0060`](../requirements/digital-ecosystem/experience-api-xapi.md#send-xapi-statements-about-a-simulation-based-learning-experience-to-the-lrs) | A Vendor **SHOULD** offer simulation modules certified for xAPI 2.0. |
| [`ECO-XAPI-0070`](../requirements/digital-ecosystem/experience-api-xapi.md#send-xapi-statements-about-a-simulation-based-learning-experience-to-the-lrs) | A Vendor **SHOULD** send xAPI statements according to the requirements set in the [Learning analytics](../requirements/curriculum/learning-analytics.md#generate-progress-and-result-statements-about-activities) section. |
| [`ECO-XAPI-0080`](../requirements/digital-ecosystem/experience-api-xapi.md#send-xapi-statements-about-a-simulation-based-learning-experience-to-the-lrs) | A Vendor **SHOULD** implement a caching mechanism to send statements at a later moment when the XR simulation module is run in offline mode. |

### XR device handover

| Label | Requirement |
| --- | --- |
| [`ECO-XR-0010`](../requirements/digital-ecosystem/xr-device-handover.md#start-xr-simulation-module-and-initiate-session) | A Vendor **MUST** offer an XR device handover protocol to launch and initialise XR simulation modules. |
