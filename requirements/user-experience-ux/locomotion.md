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

# Locomotion

Locomotion concerns the design and implementation of movement capabilities that enable users to navigate XR simulation modules through sitting, standing, and walking interactions. Consistent locomotion guidelines support Vendors in developing accessible, comfortable, and intuitive movement experiences that accommodate different user needs and interaction contexts while minimising discomfort and supporting effective learning engagement. The choice of locomotion mode is part of the fidelity of a simulation task and services its performance objectives. The requirements do not apply to Desktop simulation modules.

### Sitting

The Learner remains seated during the simulation-based learning experience. The experience is designed so that moving within the scene is not required, or teleportation is used if movement is needed. Seated mode is the most inclusive mode as it accommodates wheelchair users, Learners with reduced mobility or balance impairments. It is also the most flexible option for learning spaces where physical space is limited.&#x20;

{% hint style="success" %}
`UX-LOC-0010` An XR simulation module **MUST** place all interactable elements within a comfortable frontal arc and reach distance.

`UX-LOC-0020` An XR simulation module **SHOULD** take the seated height of the Learner into account when developing the environment to increase the sense of presence.
{% endhint %}

Research indicates sitting and moving using teleportation is the most favourable form of locomotion in terms of comfort and cybersickness compared to standing and walking. Teleportation is associated with lower cybersickness than joystick-based continuous locomotion, though it can impose a higher cognitive workload and may disrupt spatial orientation.

{% hint style="success" %}
`UX-LOC-0030` An XR simulation module **SHOULD** provide teleportation as the primary navigation method when movement through the scene is required.

`UX-LOC-0040` An XR simulation module **SHOULD** provide visual indicators of the path or destination of a teleport in order to help mitigate disorientation.
{% endhint %}

### Standing

The Learner stands in a fixed position and interacts with the environment through head rotation, upper-body movement, and hand-based input, without walking or translating through the physical space.

{% hint style="info" %}
**NOTE: Standing mode increases the sense of presence**

Standing mode increases the sense of presence compared to sitting and allows more natural interaction with environments that simulate upright real-world activities (e.g. operating equipment, examining a patient, presenting to a group).
{% endhint %}

In standing mode, Learners will naturally drift from their initial position as they turn, lean, and reach.

{% hint style="success" %}
`UX-LOC-0050` An XR simulation module **SHOULD** ensure the boundary or guardian system is correctly configured and the simulation accounts for minor positional drift without breaking interaction logic.
{% endhint %}

Standing sessions are more physically fatiguing than seated ones.

{% hint style="success" %}
`UX-LOC-0060` An XR simulation module **SHOULD** limit standing simulation session duration and provide clearly signposted rest or pause points.
{% endhint %}

Not all Learners will be able to stand for the required duration, and deployment spaces may vary. Simulation tasks designed for standing have to degrade gracefully to a seated mode with equivalent functionality, not as a reduced second-class experience. The Educator decides whether a seated mode serves the performance objectives of the simulation task.

{% hint style="success" %}
`UX-LOC-0070` An XR simulation module **SHOULD** offer a seated mode as fallback if the real-world situation being simulated normally involves standing (e.g. a clinical procedure at a bedside).

`UX-LOC-0080` An XR simulation module **SHOULD** adapt the virtual environment so that relevant objects and interaction targets are reachable and spatially coherent from a seated position.

`UX-LOC-0090` An XR simulation module **SHOULD** allow learners to adjust their virtual head height independently of the physical position so that seated learners interact at the same eye level as standing participants.
{% endhint %}

### Walking

The Learner physically walks through the real-world space, and this movement is mapped to locomotion within the virtual environment (room-scale or natural walking). Walking-based locomotion provides the strongest proprioceptive and vestibular alignment with virtual movement, which generally results in the lowest cybersickness among locomotion methods and can enhance spatial orientation and the feeling of presence. However, it places the greatest demands on physical space, physical ability, and safety infrastructure.

{% hint style="success" %}
`UX-LOC-0100` An Educator **MUST** apply walking-based experiences within a safe dedicated room that matches one of the [physical room scales defined in Training facilities](../learning-operations/training-facilities.md#physical-rooms).

`UX-LOC-0110` A Vendor **MUST** clearly communicate minimum space requirements and design the virtual environment to work within one or multiple of the [physical room scales defined in Training facilities](../learning-operations/training-facilities.md#physical-rooms).

`UX-LOC-0120` An XR simulation module **SHOULD** avoid prompting sudden movements (jumps, rapid turns, backward steps) that increase the risk of collision or falls.
{% endhint %}

Walking-based locomotion is the least accessible mode. It excludes wheelchair users and many Learners with mobility impairments by default.&#x20;

{% hint style="success" %}
`UX-LOC-0130` An XR simulation module **SHOULD** offer a seated mode as fallback.
{% endhint %}
