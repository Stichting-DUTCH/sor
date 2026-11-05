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

# Accessibility

A significant proportion of any user population will have physical or visual conditions that affect how they interact with Desktop simulation modules or XR simulation modules. Most do not necessarily prevent them from wearing and using an XR headset.

### Accessibility adjustments in learning and assessment

Accessibility adjustments are independent of the scaffolding level and remain available at all scaffolding levels (see [Scaffolding](../curriculum/simulation-module-design.md#scaffolding)).

{% hint style="success" %}
A Simulation module **MUST** enable the Educator to determine which accessibility adjustments are permitted when the simulation module is used for assessment.

A Simulation module **SHOULD** record in the learning records which accessibility adjustments were active.
{% endhint %}

### Hearing impairments

Learners can have varying degrees of hearing loss, which can affect access to spoken dialogue, instructions, and audio cues, particularly during communication training with virtual patients.

{% hint style="success" %}
A Simulation module **MUST** provide synchronised captions for spoken content required to understand or complete the simulation, including dialogue with virtual patients&#x20;

A Simulation module **MUST** describe meaningful non-speech sounds in the captions.

A Simulation module **MUST** provide visual alternatives for audio cues that convey essential information, such as alarms, notifications, or changes in a virtual patient’s condition, unless perceiving the audio cue is part of the performance objective.

A Simulation module **SHOULD** provide a transcript of spoken content and meaningful audio cues for Learners to review.

A Simulation module **SHOULD** allow Learners to adjust caption size and presentation without obscuring essential simulation content.
{% endhint %}

### Visual impairments

Learners can have common visual impairments such as colour vision deficiency, reduced visual acuity, and presbyopia.

{% hint style="success" %}
A Simulation module **MUST** reinforce colour-coded information with shape, pattern, iconography, or text labels so that Learners with colour vision deficiency can distinguish all meaningful differences.

A Simulation module **SHOULD** use a clear sans-serif typeface by default at a readable size for the target viewing distance and allow Learners to scale text size.

A Simulation module **SHOULD** allow Learners to modify brightness, contrast, and UI scale within the experience.

A Simulation module **SHOULD** offer options to reduce or disable background motion and non-essential animation for Learners with photosensitivity or visual processing differences.
{% endhint %}

### Physical limitations

Because devices are predominantly designed for able-bodied, fully sighted users with two-handed input, Vendors bear responsibility for ensuring that interaction design does not inadvertently exclude Learners whose bodies fall outside these assumptions. These include reduced mobility or range of motion (whether from wheelchair use, musculoskeletal conditions, or temporary injury).

{% hint style="success" %}
A Simulation module **SHOULD** enable one-handed interaction for all core tasks, including navigation, object manipulation, and menu access.

An XR simulation module **SHOULD** allow control remapping, allowing Learners to reassign inputs to different buttons, triggers, or modalities to accommodate individual grip patterns, reduced dexterity, or assistive devices.

An XR simulation module **SHOULD** offer alternative input modalities such as gaze-based selection, voice input, head-directed pointing.
{% endhint %}

### Cognitive and language limitations

Learners may have cognitive or language impairments resulting in differences in attention, memory, or processing speed. Learners using a language other than their first language may also need support to understand instructions and process information.

{% hint style="success" %}
A Simulation module **SHOULD** use clear, concise language and consistent terminology.&#x20;

A Simulation module **SHOULD** present instructions in manageable steps.

A Simulation module **SHOULD** explain unfamiliar terms and abbreviations, unless knowing them is part of the performance objective.

A Simulation module **SHOULD** provide a text-to-speech option for written instructions and other essential text, with controls to pause, repeat, and adjust the reading speed.

A Simulation module **SHOULD** allow Learners to control the pace of written information, including sufficient time to read and the ability to revisit instructions.

A Simulation module **SHOULD** avoid time pressure where timing is not part of the performance criteria.

A Simulation module **SHOULD** allow the Educator to extend or disable time limits.
{% endhint %}

### Simulator sickness

Simulator sickness is experienced in 20-80% of users of VR environments. This can be evaluated by comparing pre- and post-measurements by, for example, the [Simulator Sickness Questionnaire (SSQ)](https://psycnet.apa.org/doiLanding?doi=10.1037%2Ft04669-000). It can have a jarring effect on the Learner and reduce the learning experience.

{% hint style="success" %}
A Vendor **MUST** design for a broad audience taking into account people with susceptibility for simulator sickness.

An XR simulation module **SHOULD** implement smooth scene transitions (for example fade to-and-from black) instead of hard cuts.

An XR simulation module **SHOULD** avoid freezing of the display in VR. Freezing causes a mismatch between visual and sensory information and can cause an acute destabilising effect. This may be particularly dangerous when standing.

An XR simulation module **SHOULD** minimise delay time.

An XR simulation module **SHOULD** avoid prompting large head movements in VR due to the mismatch between visual and sensory information.

An XR simulation module **SHOULD** apply visual vignetting\* during locomotion, as it reduces simulator sickness.

An XR simulation module **MAY** prevent NPC avatars, other players in the same virtual environment and moving objects from coming too close to the observer as this can trigger an avoidance response.

An XR simulation module **MAY** apply passthrough\*\* in MR.

An XR simulation module **MAY** prefer MR to VR as it provides real-time visual cues of the environment, where this serves the performance objectives of the simulation task.

An XR simulation module **MAY** prefer sitting to standing locomotion as it has fewer potential balance issues, where this serves the performance objectives of the simulation task.
{% endhint %}

{% hint style="info" %}
**\*NOTE: Vignetting**

A technique used in XR applications to reduce the visible field of view during moments of artificial locomotion or rapid camera movement, typically by darkening or fading the peripheral edges of the display. Vignetting reduces the optical flow perceived in peripheral vision, which is a primary trigger for simulator sickness. It is commonly applied dynamically (increasing when the user is in virtual motion and receding when stationary) as a comfort setting that can be adjusted or disabled by the user.
{% endhint %}

{% hint style="info" %}
**\*\*NOTE: Passthrough**

A feature of enclosed (non-transparent) XR headsets that uses externally mounted cameras to capture a live video feed of the user's physical surroundings and display it on the internal screens. Passthrough allows the user to see the real world without removing the headset, and serves as the foundation for mixed reality experiences on devices that would otherwise be fully immersive. Passthrough quality varies by device in terms of resolution, color accuracy, latency, and stereoscopic depth.
{% endhint %}
