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

# Training facilities

Simulation modules require a certain level of physical and technological infrastructure within the training facilities to function properly and run smoothly.

{% hint style="success" %}
`OPS-TF-0010` An XR simulation module **MUST** run smoothly under the specified conditions for the physical room, network connectivity, and the computer or XR devices with a latency of < 20 ms and no tracking drift.
{% endhint %}

{% hint style="info" %}
**NOTE: Low latency (< 20 ms) and no tracking drift**

Simulations run smoothly when latency is low and tracking drift is prevented.

Latency is the time delay between a user's movement (or input) and the corresponding update in the virtual environment. A low latency is critical for the simulation experience because:

* Immersion: low latency makes the virtual environment feel more responsive.
* User comfort: delays between physical movement and visual feedback can cause dizziness, nausea, or motion sickness.
* Performance: In interactive simulations, delays can affect precision and the timing of user interactions.

Tracking drift is the gradual deviation between an XR headset's estimated position or orientation and its actual position or orientation over time. In XR, this can cause the user's virtual viewpoint or objects anchored in the virtual environment to slowly shift away from their intended locations.&#x20;

Examples of tracking drift are:

* Position drift: The virtual viewpoint gradually shifts, even though the user is standing still.
* Rotational drift: The headset's estimated orientation slowly changes, causing the virtual world to appear rotated or misaligned.
* Anchor drift: Virtual objects no longer appear in their original positions relative to the environment.

Common causes include accumulated sensor errors, limited visual features in the environment, poor lighting, and loss of tracking references.
{% endhint %}

### Physical rooms

Simulation-based learning activities require a safe, dedicated, and prepared room to host a consistent learning experience. Educators are responsible for organising the room. Different simulation-based learning activities require different playground sizes. Four variants are distinguished:

<table><thead><tr><th width="150.48046875">Size</th><th>Home</th><th>Small</th><th>Medium</th><th>Large</th></tr></thead><tbody><tr><td>Capacity</td><td>1 Learner</td><td>2 Learners</td><td>4 Learners</td><td>8+ Learners</td></tr><tr><td>Playground area dimensions</td><td>1m x 1m</td><td>3m x 3m</td><td>6m x 8m</td><td>10m x 15m</td></tr></tbody></table>

{% hint style="success" %}
`OPS-TF-0020` An Educator **MUST** provide a safe, dedicated, and prepared room:

* `OPS-TF-0030` A Room **MUST** include a dedicated physical playground area.
* `OPS-TF-0040` A Room **MUST** have a tracking floor within the physical playground with a:
  * High-contrast pattern (e.g. Voronoi or Cyber Camo);
  * Matte finish to prevent reflections; and,
  * Tactile texture around the boundaries (e.g. from tracking floor to rubber mat) to provide Learners with a physical warning that they are entering the buffer zone.
* `OPS-TF-0050` A Room **MUST** include a buffer zone (free from walls, furniture, or spectators) around the physical playground area.
* `OPS-TF-0060` A Room **MUST NOT** have direct sunlight. Sunlight contains infrared radiation that interferes with the tracking sensors.
* `OPS-TF-0070` A Room **MUST NOT** have reflections. Mirrors and large glass walls have to be covered or fitted with matte film.
* `OPS-TF-0080` A Room **MUST** have climate control, including ventilation and adjustable temperature, to accommodate physically demanding simulations and prevent VR hardware from overheating.
* `OPS-TF-0090` A Room **MUST** have a physical playground area of the required size (small, medium, or large).
{% endhint %}

The playground sizes also apply to the simulation-based learning experience within the XR simulation module.

{% hint style="success" %}
`OPS-TF-0100` An XR simulation module **MUST** have a digital playground area of the required size (home, small, medium, or large).
{% endhint %}

### Network connectivity

Simulation-based learning experiences depend on network stability. Moreover, simulation modules require internet access for software updates, license verification, or multiplayer functionality. Therefore, specific requirements are imposed on the network infrastructure.

Hospital networks typically enforce strict security configurations, which can limit available bandwidth and negatively impact latency. It is therefore recommended to establish a dedicated XR network that allows greater flexibility in network configuration while maintaining compliance with the hospital’s security guidelines.

{% hint style="success" %}
**Size: Home**

* `OPS-TF-0110` An Educator **SHOULD** advise Learners to use a WiFi 6 router.

**Size: Small**

* `OPS-TF-0120` An Educator **SHOULD** use a dedicated WiFi 7 network.
* `OPS-TF-0130` An Educator **SHOULD** use 10GbE (10 Gigabit Ethernet) for PCVR to connect to the dedicated WiFi 7 network.

**Size: Medium and Large**

* `OPS-TF-0140` An Educator **SHOULD** use a dedicated WiFi 7 network, only accessible for VR and related devices. This can be done by MAC filtering or an own SSID. It SHOULD NOT be accessible to not related devices (e.g. laptops and phones).
* `OPS-TF-0150` An Educator **SHOULD** use 10GbE (10 Gigabit Ethernet) for PCVR to connect to the dedicated WiFi 7 network.
* `OPS-TF-0160` An Educator **SHOULD** mount access points at a minimum height of 2.5 metres, directly above or along the perimeter of the playground area, with a clear line of sight to the user.
{% endhint %}

{% hint style="warning" icon="star" %}
**EXAMPLE: Guidelines for a secure and stable WiFi network**

The following guidelines are based on a track record in setting up network connectivity for simulation-based learning experiences.

* An Educator **SHOULD** use 10GbE (10 Gigabit Ethernet) connections for all links between the router and switches to prevent network bottlenecks.
* An Educator **SHOULD** use shielded CAT6A S/FTP cables for all wired connections to prevent interference from other electronic equipment.
* An Educator **SHOULD** implement a dedicated WiFi 7 network with:
  * A dedicated SSID;
  * P2P Blocking disabled on the wireless LAN controller (WLC) for the SSID.
  * MAC-filtering enabled, to ensure that only pre-registered headsets are granted access. No other devices are allowed on the VR network.
  * iPSK (Identity Pre-Shared Key) via Cisco ISE with an own unique PSK for each headset or implement WPA3-Enterprise (802.1X) when using a MDM solution.
  * MLO (Multi-Link Operation), allows the XR headset to communicate simultaneously across multiple frequency bands, reducing packet loss;
  * Band select disabled, switching between frequency bands can disrupt the user experience.
  * Channel width statically configured to 80 MHz (or ideally 160 MHz), for optimal performance.
  * Airtime Fairness (ATF) enabled, to prevent XR headsets from being slowed down by other devices on the network, including older headsets.
  * Multicast IGMP Snooping enabled and limited to VR wifi and ethernet.
  * WiFi Multimedia enabled, to support QoS-based prioritization of latency-sensitive XR traffic.
  * QoS Profile set to Platinum (Voice).
  * Marking of VR streaming traffic with DSCP EF (Expedited Forwarding) or CS4 (Class Selector 4 – Video).
  * Application Visibility and Control (AVC) applied, to identify and prioritize VR-specific protocols, such as Oculus/Meta Air Link.
* An Educator **SHOULD** mount the quantity of access points for the required size (small, medium, or large, see above).
* An Educator **SHOULD** mount access points at a minimum height of 2.5 metres, directly above or along the perimeter of the playground area, with a clear line of sight to the user.
{% endhint %}

### Devices

XR simulation modules require a dedicated XR device.&#x20;

{% hint style="success" %}
`OPS-TF-0170` An Educator **MUST** provide dedicated and clean XR devices.

`OPS-TF-0180` An Educator **MUST** install all XR simulation modules and their required updates on XR devices.

`OPS-TF-0190` An Educator **SHOULD** manage XR devices with an XR Device Management solution for XR devices.
{% endhint %}

{% hint style="warning" icon="star" %}
**EXAMPLE: XR devices hygiene**

XR devices are used by multiple Learners. To enhance hygiene, an Educator could:

* use silicone or PU leather facial interfaces that are removable and can be disinfected.
* clean facial interfaces regularly with UV-C disinfection (e.g. Uvisan VR12 or Cleanbox cabinet). These devices eliminate 99.9% of bacteria in 2 minutes using UV light.
{% endhint %}

{% hint style="warning" icon="star" %}
**EXAMPLE: Technical requirements for XR devices**

In selecting XR devices, an Educator should consider the following options:

* Support for WiFi 7&#x20;
* Ability to preserve the user's position and orientation when a simulation is paused and resumed after a break.
{% endhint %}

XR simulation modules relying on a PCVR require a dedicated computer:

{% hint style="success" %}
`OPS-TF-0200` An Educator **MUST** provide a dedicated computer that is not used for any other tasks during the simulation.

`OPS-TF-0210` An Educator **MUST** provide a dedicated computer capable of running the simulation at 72 Hz or 90 Hz, depending on the XR device, without frame drops.
{% endhint %}

Physical and AR simulation-based learning experiences may require a manikin or part-task trainer.

{% hint style="success" %}
`OPS-TF-0220` An Educator **MUST** provide the manikins or part-task trainers that the simulation-based learning activity requires.
{% endhint %}
