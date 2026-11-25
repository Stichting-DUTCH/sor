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

# Learning analytics

Learning analytics involves the collection, analysis, and interpretation of learning record data generated through learning experiences to understand learner behaviour, performance, and progress. These insights support the identification of learning needs, the evaluation of educational effectiveness, and the continuous improvement of learning activities and course design.

<figure><img src="../../.gitbook/assets/learning_analytics_anatomy.png" alt=""><figcaption><p>Figure 1. Learning analytics anatomy</p></figcaption></figure>

The diagram above shows the 'anatomy' of critical elements required for learning analytics. The elements are based on the terms used within the Experience API (xAPI) standard as prescribed in the [Digital Ecosystem](../digital-ecosystem/conceptual-design.md) section of this SoR.

{% include "../../.gitbook/includes/wip-learning-analytics-ana....md" %}

### Purpose of learning analytics

Learning record data is only meaningful when it answers a question about learning. The Educator therefore determines first what the data is used for. Learning record data from simulation-based learning experiences can serve four purposes:

* **Feedback to the Learner:** insight into the own performance and development.
* **Monitoring progress by the Simulation trainer:** targeted feedback and preparation of the debriefing. Data shows aspects that are hard to observe, such as how many seconds it took a Learner to recognise a deviation.
* **Assessment:** evidence for the assessment of Learners (see [Assessment](assessment.md)).
* **Evaluation:** insight into whether a simulation-based learning activity achieves its intended effect (see [Curriculum alignment](curriculum-alignment.md), [Evaluation and improvement](curriculum-alignment.md#step-4.-evaluation-and-improvement)).

{% hint style="success" %}
#### LA-010 <a href="#la-010" id="la-010"></a>

An Educator **SHOULD** determine for which purposes learning record data of a simulation-based learning experience is used: feedback to the Learner, monitoring progress, assessment and/or evaluation.
{% endhint %}

### Breakdown of simulation module into a hierarchy of activities

Learning analytics starts with a clear breakdown of a learning experience into smaller activities. The _Activities_ block in the diagram shows a hierarchy with the following levels:

* **Simulation module:** the highest level allowing Vendors to send statements about the progress of the learning experience (e.g. launching, initiating, and completing).
* **Simulation task:** the middle level allowing Vendors to send statements about a specific simulation task in a simulation module. Again, the statement is particularly about the progress of the learning experience and not so much about the actual performance of the Learner.
* **Performance objective:** the lowest and most detailed level, allowing Vendors to send statements about the performance objectives of a simulation task. This statement does include the actual performance metrics about the Learner, measured against the performance criteria that specify the performance objective.
* **Key decision moment:** the lowest and most detailed level, allowing Vendors to send statements about key decision moments in whole-task practice. This statement includes actual performance metrics about the Learner.

{% hint style="info" %}
**NOTE: Performance criteria specify the expected performance**

For each performance objective, performance criteria can be defined that specify the expected performance (see [Curriculum alignment](curriculum-alignment.md)). The result of a statement at the level of a performance objective can include the result per performance criterion.

Orientation-based practice has no performance objectives and no key decision moments. Statements about orientation-based practice therefore remain at the level of the simulation module and the simulation task.
{% endhint %}

{% hint style="warning" icon="star" %}
**EXAMPLE: CPR training simulation module**

An example breakdown of a simulation module into the activities to send statements for, followed by examples of statements.

* **Simulation task 1 (orientation-based practice):** Explore the manikin and the feedback display. No performance objectives; progress statements only.
* **Simulation task 2 (part-task practice):** Perform chest compressions.
  * _Performance objective:_ Performs chest compressions of adequate quality. Performance criteria: compression depth 5–6 cm; compression rate 100–120 per minute; full chest recoil; interruptions shorter than 10 seconds.
* **Simulation task 3 (whole-task practice):** Perform CPR for a patient with a cardiac arrest in the recovery room.
  * _Performance objective:_ Starts CPR without delay after recognising a cardiac arrest. Performance criteria: checks response and breathing within 10 seconds; calls for help and starts chest compressions immediately after recognition.
  * _Performance objective:_ Performs chest compressions and ventilations of adequate quality. Performance criteria: as in simulation task 2, plus a compression-to-ventilation ratio of 30:2 and visible chest rise with each ventilation.
  * _Key decision moment:_ The AED advises a shock. Expected decision: ensure that nobody touches the patient, deliver the shock and resume compressions immediately.
  * _Key decision moment:_ Acute deviation, ventilations do not make the chest rise. Expected decision: reposition the airway and retry, without interrupting compressions for longer than 10 seconds.

Examples of statements, in plain language:

* **Progress statement:** Learner X completed simulation task 1 “Explore the manikin and the feedback display” of the CPR training module.
* **Result statement at the level of a performance objective:** Learner X, simulation task 2, performance objective “Performs chest compressions of adequate quality”: compression depth 4.5 cm (criterion not met), compression rate 112 per minute (met), full chest recoil (met), longest interruption 6 seconds (met).
* **Result statement at the level of a key decision moment:** Learner X, simulation task 3, key decision moment “The AED advises a shock”: delivered the shock after checking that nobody touched the patient; compressions resumed after 4 seconds (expected decision).
* **Feedback statement:** Simulation trainer Z gave Learner X feedback on simulation task 2: “Mind your posture; lock your arms to reach the right compression depth.”
{% endhint %}

### Generate progress and result statements about activities

Each simulation-based learning experience requires a different level of capturing learning records. For example orientation-based practice only requires statements on the level of the simulation module and the simulation task and includes only progress statements. On the other end of the spectrum, a whole-task practice used for summative assessment requires statements on all levels, including statements about key decision moments.

An ActivityStatement includes one of the activity levels from the hierarchy in the object attribute. In case it is a middle or low level, the parent activity is included in the context. The statement is about a certain Learner. Therefore the ActivityStatement includes this Learner in the Actor attribute. Educators want to track statements for each learning experience. Therefore, a unique reference to the learning experience is added into the context of the statement. The learning experience refers to a learning activity enabling the Educator to aggregate learning records from all learning experiences.

{% hint style="success" %}
#### LA-020 <a href="#la-020" id="la-020"></a>

A Simulation module **SHOULD** generate progress statements about simulation modules and simulation tasks.
{% endhint %}

{% hint style="success" %}
#### LA-030 <a href="#la-030" id="la-030"></a>

A Simulation module **SHOULD** generate result statements at the level of performance objectives for part-task practice.
{% endhint %}

{% hint style="success" %}
#### LA-040 <a href="#la-040" id="la-040"></a>

A Simulation module **SHOULD** generate result statements at the level of performance objectives and key decision moments for whole-task practice.
{% endhint %}

A result can only be interpreted together with the circumstances in which it was achieved. A result with support differs from a result without support, and practice data differs from assessment data. Therefore, the context of a result statement includes these circumstances.

{% hint style="success" %}
#### LA-050 <a href="#la-050" id="la-050"></a>

A Simulation module **SHOULD** include in the context of each result statement the complexity level and the scaffolding level at which the Learner performed the simulation task, whether the task ran as practice or as assessment where the Educator has set this, the version of the simulation module, and, for simulation modules performed by multiple Learners, the role of the Learner.
{% endhint %}

A result statement describes the performance of the Learner in a simulation task, measured against its performance criteria: whether each performance criterion was met or not met, a score where applicable, the duration in relation to the time standard, and the decision at each key decision moment. A result statement is not a judgement on the competence of the Learner or on a level of supervision; such decisions are made by the Educator and in the workplace (see [Assessment](assessment.md)).

{% hint style="success" %}
#### LA-060 <a href="#la-060" id="la-060"></a>

A Simulation module **MUST NOT** include in a statement a judgement on the competence of the Learner or on a level of supervision.
{% endhint %}

### Generate feedback statements about Learners

The diagram also includes an ActorStatement. This statement does not have an activity as object but refers to a Learner. The ActorStatement allows Vendors to send different kind of feedback data to the Learning Record Store of the Educator. The actor sending the feedback is in the example above a Simulation trainer. The ActorStatement is also used for observations of an Assessor, if the simulation module provides an observation instrument (see [Assessment](assessment.md)).

{% hint style="success" %}
#### LA-070 <a href="#la-070" id="la-070"></a>

A Simulation module **SHOULD** generate feedback statements for the given feedback by the Simulation trainer.
{% endhint %}

{% hint style="success" %}
#### LA-080 <a href="#la-080" id="la-080"></a>

A Simulation module **MAY** include in a feedback statement the simulation task to which the feedback relates, when the feedback is given on a specific simulation task.
{% endhint %}

{% hint style="success" %}
#### LA-090 <a href="#la-090" id="la-090"></a>

A Simulation module that provides an observation instrument **SHOULD** generate statements for the observations of the Assessor, related to the performance objectives of the simulation task.
{% endhint %}

### Access to learning record data

Who may view which learning record data depends on how the Educator uses a simulation-based learning activity, for example as practice or as assessment. Learners benefit from access to their own data, for example to discuss their progress with a Supervisor or to include it in their portfolio.

{% hint style="success" %}
#### LA-100 <a href="#la-100" id="la-100"></a>

Both Parties **SHOULD** enable a Learner to view and export their own learning record data.
{% endhint %}
