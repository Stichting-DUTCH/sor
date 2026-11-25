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

# Simulation module design

Simulation module design describes how a simulation module supports the simulation tasks within a learning activity: whole-task practice, part-task practice and orientation-based practice. Simulation tasks can be practised with or without a scenario, individually or in a team, and in any simulation modality: screen-based, XR, manikin-based or with simulated patients.

Each whole-task practice and each part-task practice is directed at performance objectives and has performance criteria that are used for feedback and assessment. The Script elaborates each simulation task in content and technical terms. The level and type of fidelity are chosen to serve the performance objectives; higher fidelity does not necessarily lead to more effective learning. The requirements and metadata in this theme provide the information an Educator needs for Curriculum alignment.

### Alignment with the curriculum framework

To fit a simulation module into a course, an Educator needs to know which parts of the curriculum framework it addresses, for whom, and at which entry level.

{% hint style="success" %}
#### SMD-010 <a href="#smd-010" id="smd-010"></a>

A Vendor **MUST** state the EPA activities or cross-EPA learning activities that each simulation module addresses.
{% endhint %}

{% hint style="success" %}
#### SMD-020 <a href="#smd-020" id="smd-020"></a>

A Vendor **SHOULD** state the performance objectives of each whole-task practice and each part-task practice as observable behaviour of the Learner.
{% endhint %}

### Simulation module and script

A simulation module consists of simulation tasks: whole-task practice, part-task practice and orientation-based practice. The Script is the content-related and technical elaboration of a simulation task. For a part-task practice, the Script describes the procedure to be practised. For a manikin or a simulated patient, the Script includes the instructions on what is triggered when. The guide for the Simulation trainer translates the Script into what the Simulation trainer needs to prepare, guide and debrief a simulation task. For a simulation task with adjustable scenario variables, the guide describes the scenario variables, their possible values and their effect on the course of the task, instead of each scenario variant.

{% hint style="success" %}
#### SMD-030 <a href="#smd-030" id="smd-030"></a>

A Vendor **MUST** provide for each simulation module a guide for the Simulation trainer that describes the performance criteria of each simulation task.
{% endhint %}

{% hint style="success" %}
#### SMD-040 <a href="#smd-040" id="smd-040"></a>

A Vendor **SHOULD** describe in the guide for the Simulation trainer the information needed to prepare, guide and debrief each simulation task.
{% endhint %}

{% hint style="warning" icon="star" %}
**EXAMPLE: What content to include in a guide?**

* The expected course of each simulation task and the response of the simulation to the actions of the Learner.
* The errors that Learners commonly make in each part-task practice.
* Focus points for the prebriefing and debriefing that relate to the performance criteria.
* For simulation modules performed by multiple Learners: observation assignments and focus points for the debriefing on collaboration.
{% endhint %}

### Simulation tasks

The complexity level describes the care situation of a simulation task, based on the complexity factors. It is independent of the Learner: a complex task can be difficult for a beginner and easy for an expert. The scaffolding level describes the support within a simulation task (see [Scaffolding](simulation-module-design.md#scaffolding)). Neither the complexity level nor the scaffolding level is a level of supervision of an EPA, and performing a simulation task at any complexity level or scaffolding level is not an entrustment decision. A whole-task practice can be more complex than the EPA it prepares for.

{% hint style="success" %}
#### SMD-050 <a href="#smd-050" id="smd-050"></a>

A Vendor **MUST** record the time a Learner takes to complete each whole-task practice and each part-task practice that has a time standard, in a desktop or XR simulation module.
{% endhint %}

### Scaffolding

The scaffolding level describes the support the Learner receives within a simulation task. The scale has four levels:

* Guided: the simulation task is demonstrated or led step by step.
* Supported: procedural information and hints are available throughout.
* Cued: cues are given only when the Learner deviates from the intended course.
* Unsupported: no cues; the Learner receives intrinsic feedback only.

The scale runs parallel to, but is not equal to, the levels of supervision of an EPA. It describes the support to the Learner, not who is present, and performing a simulation task at any scaffolding level is not an entrustment decision. The support is reduced as the Learner progresses. The Educator determines the scaffolding level at which Learners perform each simulation task. How cues are presented is addressed in User experience (see [Tutorials and cues](../user-experience-ux/tutorials-and-cues.md)).

{% hint style="success" %}
#### SMD-060 <a href="#smd-060" id="smd-060"></a>

A Vendor **SHOULD** enable the Simulation trainer to set the scaffolding level of a simulation task per Learner.
{% endhint %}

{% hint style="success" %}
#### SMD-070 <a href="#smd-070" id="smd-070"></a>

A Vendor **SHOULD** provide cues in line with the scaffolding level of the simulation task.
{% endhint %}

### Scenario

A scenario places a whole-task practice in a professionally relevant situation. To select and use a simulation module, an Educator needs to know who participates and in which roles, what the case is about, which elements can be adjusted and by whom, and how the Learner can interact with the patient, other roles and objects.

{% hint style="success" %}
#### SMD-080 <a href="#smd-080" id="smd-080"></a>

A Vendor **SHOULD** make the course of a scenario depend on the actions and decisions of the Learner.
{% endhint %}

{% hint style="success" %}
#### SMD-090 <a href="#smd-090" id="smd-090"></a>

A Vendor **SHOULD** offer multiple scenarios for the same performance objective that vary in patient characteristics or context.
{% endhint %}

{% hint style="success" %}
#### SMD-100 <a href="#smd-100" id="smd-100"></a>

A Vendor **SHOULD** enable the Simulation trainer to assign the roles in a simulation module performed by multiple Learners, including observing roles.
{% endhint %}

### Progression and flexible routes

The Educator determines the sequence of simulation-based learning activities. A simulation module supports flexible learning paths by allowing the Educator and the Simulation trainer to determine access, sequence and the level of support, rather than having these decisions dicated by the simulation module.

{% hint style="success" %}
#### SMD-110 <a href="#smd-110" id="smd-110"></a>

A Vendor **SHOULD NOT** restrict access to a simulation task based on the completion of other simulation tasks, unless the Educator sets this restriction in the simulation module.
{% endhint %}

{% hint style="success" %}
#### SMD-120 <a href="#smd-120" id="smd-120"></a>

A Vendor **SHOULD** enable the Learner to choose the next simulation task, unless the Educator restricts this choice in the simulation module.
{% endhint %}

### Connection with the workplace

To connect a simulation-based learning activity to the workplace, Educators, Workplace instructors and Supervisors need to know how the simulation differs from the workplace.

{% hint style="success" %}
#### SMD-130 <a href="#smd-130" id="smd-130"></a>

A Vendor **SHOULD** describe for each whole-task practice the aspects in which the simulation differs from the workplace, such as equipment, team composition, time pressure or the responses of the patient.
{% endhint %}

### Prebriefing and debriefing

Prebriefing and debriefing refer to the educational preparation before and the reflective conversation after a simulation task. They are not the same as the introduction message and the closing message within the simulation. These messages can contain part of the prebriefing or debriefing, but do not replace it, except in a simulation task without a Simulation trainer. In that case, such as in SimZone 0, the Learner reflects through self-debriefing. An orientation to the simulation environment is addressed in User experience ([Tutorials](../user-experience-ux/tutorials-and-cues.md#tutorials)).

{% hint style="success" %}
#### SMD-140 <a href="#smd-140" id="smd-140"></a>

A Vendor **MUST** provide the Learner with the performance objectives and performance criteria of each whole-task practice and each part-task practice before the Learner starts it, within the simulation or in preparatory material.
{% endhint %}

{% hint style="success" %}
#### SMD-150 <a href="#smd-150" id="smd-150"></a>

A Vendor **SHOULD** provide reflection prompts for the Learner after completion of a simulation module intended for SimZone 0.
{% endhint %}

### Feedback

Feedback is information given to the Learner about their performance in relation to the performance criteria, aimed at improving learning. A Learner receives feedback from the simulation module and from the Simulation trainer; both relate to the same performance criteria. Corrective feedback addresses the correct performance of procedures and is given as soon as possible. Cognitive feedback addresses the approach, reasoning and choices of the Learner and is given after the simulation task. How cues are presented is addressed in User experience ([Tutorials and cues](../user-experience-ux/tutorials-and-cues.md)).

{% hint style="success" %}
#### SMD-160 <a href="#smd-160" id="smd-160"></a>

A Vendor **MUST** provide the Learner with feedback related to the performance criteria of each whole-task practice and each part-task practice in a simulation module intended for SimZone 0.
{% endhint %}

{% hint style="success" %}
#### SMD-170 <a href="#smd-170" id="smd-170"></a>

A Vendor **SHOULD** enable the Simulation trainer to record feedback on a simulation task as part of the learning record.
{% endhint %}

### Cognitive load

Cognitive load in a simulation task is managed through its complexity level, its scaffolding level, and the information the Learner receives before and during the task. Beyond the task itself, Learners may need to orient in the simulation environment, operate equipment or devices, and filter stimuli; these are sources of extraneous cognitive load that do not contribute to the performance objective. Immersive environments such as XR place additional demands on working memory: Learners must simultaneously orient in 3D space, manage input devices and filter continuous visual and auditory stimuli. When cognitive load exceeds working memory capacity, learning degrades, regardless of how compelling the experience feels.

{% hint style="success" %}
#### SMD-180 <a href="#smd-180" id="smd-180"></a>

A Vendor **SHOULD** leave out details that do not serve the performance objective, unless they are part of the simulation task by design.
{% endhint %}

{% hint style="success" %}
#### SMD-190 <a href="#smd-190" id="smd-190"></a>

A Vendor **SHOULD** present information that belongs together close together, in place and in time.
{% endhint %}

{% hint style="success" %}
#### SMD-200 <a href="#smd-200" id="smd-200"></a>

A Vendor **SHOULD** use signalling to direct the attention of the Learner to task-relevant elements, in line with the scaffolding level of the simulation task.
{% endhint %}

{% hint style="success" %}
#### SMD-210 <a href="#smd-210" id="smd-210"></a>

A Vendor **SHOULD** divide complex simulation tasks into segments.
{% endhint %}

### Version and quality

Simulation modules change over time, for example when professional guidelines are updated or when the way of scoring is adjusted. A new version can affect the alignment with the curriculum and the comparability of learning results over time.

{% hint style="success" %}
#### SMD-220 <a href="#smd-220" id="smd-220"></a>

A Vendor **MUST** inform the Educator of each new version of a simulation module and of the changes in its content.
{% endhint %}

{% hint style="warning" icon="star" %}
**EXAMPLE: Demonstrating the quality of a simulation module**

A Vendor can demonstrate the quality of a simulation module by describing:

* who reviewed the content, for example practicing professionals and teachers from the relevant field who were not involved in its development;
* which professional guidelines the content was checked against;
* how the simulation module was pilot tested with the target group;
* what was changed based on the review and the pilot, for example in the version history.
{% endhint %}
