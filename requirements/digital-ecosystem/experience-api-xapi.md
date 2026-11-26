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

# Experience API (xAPI)

The [conceptual design](conceptual-design.md) builds upon the capabilities of the [Experience API (xAPI)](https://opensource.ieee.org/xapi/xapi-base-standard-documentation) to enable a Vendor to report learning record statements from a simulation-based learning experience to the Learning Record Store of an Educator.

### Detailed design

The diagram below shows how xAPI is used to share learning records as xAPI Statements from Vendors to Educators.

<figure><img src="../../.gitbook/assets/xapi.png" alt=""><figcaption><p>Figure 1. Detailed design – Experience API (xAPI) </p></figcaption></figure>

### Initial setup between Educator and Vendor

xAPI requires an initial setup between Educator and Vendor. In the diagram this process is shown as _Configure xAPI registration_.&#x20;

In this process all relevant authentication credentials are exchanged. The Technical support officer from an Educator registers all required credentials via the xAPI admin UI of the Simulation module Controller from the Vendor.

#### XAPI-010 <a href="#xapi-010" id="xapi-010"></a>

{% hint style="success" %}
An Educator **SHOULD** use a an LRS certified for xAPI 2.0.
{% endhint %}

#### XAPI-020 <a href="#xapi-020" id="xapi-020"></a>

{% hint style="success" %}
An Educator **SHOULD** set up the xAPI Statement API connection between Educator and Vendor.
{% endhint %}

#### XAPI-030 <a href="#xapi-030" id="xapi-030"></a>

{% hint style="success" %}
A Vendor **SHOULD** offer an xAPI Admin UI enabling Technical support officers from Educator to set up an xAPI Statement API connection with their LRS.
{% endhint %}

A Vendor needs to have the details about the LRS to be able to send xAPI statements about a simulation-based learning experience from a Learner to the LRS.

{% include "../../.gitbook/includes/wip-analytics-endpoint-ser....md" %}

#### XAPI-050 <a href="#xapi-050" id="xapi-050"></a>

{% hint style="success" %}
An Educator **SHOULD** share `endpoint_url`, `token_url`, and `scopes` out-of-band during the initial setup between Vendor and Educator.
{% endhint %}

#### XAPI-060 <a href="#xapi-060" id="xapi-060"></a>

{% hint style="success" %}
An Educator **MAY** ensure its LMS includes the Analytics endpoint claim as a [Vendor specific extension claim](https://www.imsglobal.org/spec/lti/v1p3/#vendor-specific-extension-claims) in the launch request.
{% endhint %}

### Send xAPI statements about a simulation-based learning experience to the LRS

A Learner engages in a simulation-based learning experience in a simulation module of the Vendor. The Vendor tracks progress, performance objectives (with their performance criteria), and key decision moments of the Learner. In the diagram this process is shown as _Launch simulation module_ and _Learn in simulation module_.&#x20;

The Simulation module Controller is responsible for sending the xAPI statements as a Learning Record Provider (LRP) to the LRS of the Educator. The Access Handler is responsible for sending the `Launch` and `Abandoned` statements to the LRS (see below). The other statements are based on events within the simulation module. Therefore, the Simulation module Controller has a Statement listener to retrieve Statement events from the simulation module.

{% hint style="info" %}
**NOTE: Statement events logic intentionally not documented**

The diagram intentionally does not include any services involved in creating and posting Statement events. This is the responsibility of the Vendor and can be performed within the Simulation module or in a backend service.
{% endhint %}

The Learner enters the simulation module and starts learning. The simulation module is responsible for generating Statement events. These events are processed by the Statement listener interface of the Learning Record Provider (LRP) application service. The LRP transforms the Statement events into the xAPI Statement format and sends them to the LRS of the Educator. The LRS offers the Statement API application interfaces to serve the Learning Record Provider (LRP) application service of the Simulation module Controller. The Learning Record Provider (LRP) sends the following xAPI statements:

<table><thead><tr><th width="133">Verb</th><th>Description</th></tr></thead><tbody><tr><td><code>Launched</code></td><td>Indicates that the simulation module was successfully launched. The Access Handler is responsible for sending this Statement to the LRS.</td></tr><tr><td><code>Abandoned</code></td><td>Indicates that the simulation module session was abnormally terminated by a Learner's action (or due to a system failure). The Access Handler is responsible for sending this Statement to the LRS.</td></tr><tr><td><code>Initialized</code></td><td>Used by the Simulation module to indicate that it has been fully initialised. The "Initialized" statement MUST follow, within a reasonable period of time, the "Launched" statement created by the Access Handler.</td></tr><tr><td><code>Completed</code></td><td>Indicates the Learner viewed or did all of the relevant activities in a simulation module.</td></tr><tr><td><code>Terminated</code></td><td>Indicates that the simulation module was terminated by the Learner and that the simulation module will not be sending any more statements for the launched session.</td></tr><tr><td><code>Passed</code></td><td>The Learner attempted and succeeded in a judged activity in the simulation module.</td></tr><tr><td><code>Failed</code></td><td>The Learner attempted and failed in a judged activity in the simulation module.</td></tr></tbody></table>

{% include "../../.gitbook/includes/work-in-progress-dutch-xap....md" %}

#### XAPI-070 <a href="#xapi-070" id="xapi-070"></a>

{% hint style="success" %}
A Vendor **SHOULD** offer simulation modules certified for xAPI 2.0.
{% endhint %}

#### XAPI-080 <a href="#xapi-080" id="xapi-080"></a>

{% hint style="success" %}
A Vendor **SHOULD** send xAPI statements according to the requirements set in the [Learning analytics](../curriculum/learning-analytics.md#generate-progress-and-result-statements-about-activities) section.
{% endhint %}

#### XAPI-040 <a href="#xapi-040" id="xapi-040"></a>

{% hint style="success" %}
A Vendor **SHOULD** implement a caching mechanism to send statements at a later moment when the XR simulation module is run in offline mode.
{% endhint %}

### Analyse and evaluate learning records

A Learner, Simulation trainer, or Course designer wants to analyse and evaluate the performance of Learners. In the diagram this process is shown as _Analyse and evaluate learning records_.&#x20;

The Learning Dashboard application component serves this purpose. The Learning Dashboard uses the:

* Learning Record Consumer (LRC) service to retrieve statements from the LRS.
* Learning analytics engine to interpret, convert, and relate statements to other data (e.g. courses, learning activities, or enrolment data) and create learning records. To enhance reading, the diagram does not describe how this data is shared with the Learning Dashboard.&#x20;
* Learning analytics reporter to present learning record data to Learners, Simulation trainers or Course designers in the Dashboard UI interface.

{% hint style="info" %}
**NOTE: LRS and Learning dashboard are responsibility of the Educator**

The LRS in itself does not directly serve business processes. It is a registering component ensuring all Statements about learning experiences of Learners engaging in Tools are registered correctly.

The Learning Dashboard interacts directly with the LRS. As both systems lie within the environment of the Educator no additional requirements or obligations are included in this SoR. Interpreting the Statements and converting them to Learning records is the responsibility of the Educator.
{% endhint %}
