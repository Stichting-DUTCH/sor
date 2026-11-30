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

# Tutorials and cues

Tutorials and cues help users understand how to operate simulation modules effectively by providing step-by-step instructions and guidance throughout the process. They make it easier for users to navigate the interface, understand the available features, and perform tasks correctly. By offering timely support and clarifying complex functions, tutorials and cues can reduce errors, improve user confidence, and enhance the overall learning experience.

### Tutorials

Users need to familiarise themselves with controls and locomotion before entering the actual simulation experience. A tutorial can be offered as an orientation-based practice.

{% hint style="success" %}
`UX-TC-0010` A Vendor **MUST** have a tutorial explaining interaction affordances of a simulation module.
{% endhint %}

{% hint style="warning" icon="star" %}
**EXAMPLE: Desktop simulation module interaction affordances**

Desktop simulation modules allow users to practise tasks, explore scenarios, and interact with virtual environments using a computer, laptop, or tablet.

These simulations can range from simple two-dimensional (2D) interfaces to fully interactive three-dimensional (3D) environments. Unlike XR simulations, they do not require specialised equipment such as VR headsets. Instead, users interact with the simulation through familiar input methods, such as a mouse, keyboard, or touchscreen.

Desktop and web-based simulation modules can use the following input affordances:

<table><thead><tr><th width="209.21484375">Interaction affordance</th><th>Description</th></tr></thead><tbody><tr><td>Mouse and cursor</td><td>Mouse-based interaction is one of the primary input methods for desktop simulations. Users interact with virtual environments through a cursor, allowing them to select, activate, move, and manipulate virtual objects or interface elements.</td></tr><tr><td>Keyboard</td><td>Keyboard input allows users to navigate environments, execute commands, and interact with simulated systems through individual keys or key combinations. Common applications include character movement, triggering actions, navigating menus, entering text, and using shortcuts.</td></tr><tr><td>Touchscreen</td><td>Touchscreen input enables users to interact directly with simulation elements using their fingers on touch-enabled laptops and tablets. These inputs provide a direct method of interacting with digital objects without requiring a mouse or keyboard.</td></tr><tr><td>Gamepad and joystick</td><td>Gamepads and joysticks provide an alternative input method for navigating and interacting with desktop simulations. These devices typically feature analog sticks, directional controls, buttons, and triggers, allowing users to control movement, camera perspectives, and simulated actions.</td></tr><tr><td>Voice</td><td>Voice-based interfaces enable users to execute commands, provide verbal responses, or interact with simulated characters through speech recognition. This input method can support communication training, conversational scenarios, and hands-free operation. Voice input requires microphone access and compatible speech-processing technology.</td></tr></tbody></table>
{% endhint %}

{% hint style="warning" icon="star" %}
**EXAMPLE: XR simulation module interaction affordances**

Extended Reality (XR) refers to the spectrum of immersive technologies that merge the physical and digital, including _Virtual Reality (VR), Augmented Reality (AR), and Mixed Reality (MR)_.

VR and MR typically refer to environments where the user is wearing a head mounted device commonly referred to as an XR headset. MR is achieved using cameras on the front of the headset relaying visual information of the user’s environment to the user. AR can be achieved using an XR headset but also using a phone or tablet where digital information is overlaid on the device’s camera image.

XR simulation modules can use the interaction affordances offered by XR devices:

<table><thead><tr><th width="209.21484375">Interaction affordance</th><th>Description</th></tr></thead><tbody><tr><td>6DoF Controllers</td><td>Six degrees-of-freedom (6DoF) controllers remain a widely used input method in standalone VR systems. These controllers typically feature buttons, analog sticks, and capacitive touch sensors, along with spatial tracking to allow users to reach, grab, point, and manipulate virtual objects.</td></tr><tr><td>Hand tracking</td><td><p>Hand tracking systems use embedded cameras and machine learning to detect and model hand gestures in real-time without the need for external controllers.</p><p></p><p><em>Meta’s Quest hand tracking and Apple's hand gesture model in visionOS are examples of this technology.</em></p></td></tr><tr><td>Voice</td><td>Voice-based interfaces are increasingly supported in XR ecosystems, enabling users to execute commands, navigate menus, or input data using speech.</td></tr><tr><td>Eye gaze and head pose</td><td>Eye tracking, integrated in systems like the Vision Pro, provides a high-bandwidth, low-latency input channel by enabling gaze-based selection and attention modelling. Similarly, head pose is commonly used for viewport-based navigation and interaction targeting.</td></tr></tbody></table>
{% endhint %}

### Cues

The purpose of cues is to help the Learner understand the next steps they must take in a simulation module. As the Learner progresses, the scaffolding level is gradually reduced, encouraging greater independence and problem solving.

{% hint style="info" %}
NOTE: Scaffolding

The scaffolding levels and the related requirements are described as part of simulation module design (see [Scaffolding](../curriculum/simulation-module-design.md#scaffolding)). Cues in a simulation module support the scaffolding level of the simulation task.
{% endhint %}

{% hint style="success" %}
`UX-TC-0020` A Simulation module **MUST** offer additional guidance during the session (e.g. via help menus, tool tips, or wrist-mounted VR help), unless the simulation task runs at the scaffolding level _Unsupported_.

`UX-TC-0030` A Simulation module **SHOULD** include cues to guide a Learner.
{% endhint %}

{% hint style="warning" icon="star" %}
**EXAMPLE: Cues at the four scaffolding levels**

_Guided_

* Digital colleague: a digital colleague demonstrates or leads the task step by step.
* Ghost outlines animated: show the task the Learner needs to perform.

_Supported_

* Hint button: gives basic hints towards the next steps in the scenario throughout the activity, but does not walk the Learner through the whole simulation.
* Ghost outline: shows the target location of the item the Learner is holding.

_Cued_

* Flashing outlines/overlays: appear only when the Learner deviates from the intended course, for example to draw attention to an item to pick up.

_Unsupported_

* No cues; the Learner receives intrinsic feedback only.

Whether a cue belongs to supported or cued depends on whether it is always available or only appears when the Learner deviates.
{% endhint %}
