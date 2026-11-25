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

# Learning Tools Interoperability (LTI)

The [conceptual design](conceptual-design.md) builds upon the capabilities of the [Learning Tools Interoperability (LTI)](https://www.1edtech.org/standards/lti) standard to connect and integrate simulation modules from Vendors into Learning Management Systems (LMS) from Educators. LTI Advantage offers a range of capabilities:

* **Learning Tools Interoperability (LTI) 1.3** allows a Learner to launch a simulation module from the LMS without logging into each simulation module.
* **LTI Deep Linking 2.0 (DL)** allows an Educator to integrate simulation modules into an LMS.
* **LTI Assignment and Grade services 2.0 (AGS)** provides a way to create a gradebook column and post grades associated with simulation modules.

{% hint style="info" %}
**NOTE: Names and Role Provisioning Services 2.0 (NRPS)**

LTI Advantage also offers the possibility to provide access to data about users and their roles within organisations (e.g. educators, platform, or course). The SoR does not use this capability in the current version. We focus on Learners accessing simulation modules anonymously.
{% endhint %}

### Detailed design

The diagram below shows how LTI is used to integrate simulation modules from Vendors into the LMS from Educators. LTI uses the generic term Tool in its specification document. In this SoR, we use the term Simulation module, being a specialisation of a Tool.

<figure><img src="../../.gitbook/assets/lti.png" alt=""><figcaption><p>Figure 1. Detailed design – Learning Tools Interoperability (LTI)</p></figcaption></figure>

LTI supports the following use cases:

* [UC3: Find and assign simulation-based learning activities](../../appendices/use-cases.md#uc3.-find-and-assign-simulation-based-learning-activities)
* [UC4: Access and use simulation modules](../../appendices/use-cases.md#uc4.-access-and-use-simulation-modules)
* [UC5: Analyse and evaluate simulation-based learning experiences](../../appendices/use-cases.md#uc5.-analyse-and-evaluate-simulation-based-learning-experiences)

### Initial setup between Educator and Vendor

LTI requires an initial setup between Educator and Vendor. In the diagram this process is shown as _Configure LTI registration_.&#x20;

In this process all relevant authentication credentials (e.g. clientId, registration and deployment identifiers) are exchanged. The Technical support officer from an Educator registers all required credentials via the LTI admin UI of the LMS from the Educator and the Simulation module Controller from the Vendor.

{% hint style="success" %}
#### LTI-010 <a href="#lti-010" id="lti-010"></a>

An Educator **MUST** use an LMS certified for LTI 1.3.
{% endhint %}

{% hint style="success" %}
#### LTI-020 <a href="#lti-020" id="lti-020"></a>

An Educator **SHOULD** use an LMS certified for LTI Deep Linking 2.0 (DL), and LTI Assignment & Grade Services 2.0 (AGS).
{% endhint %}

{% hint style="success" %}
#### LTI-030 <a href="#lti-030" id="lti-030"></a>

An Educator **MUST** set up the LTI connection between LMS and Vendor.
{% endhint %}

{% hint style="success" %}
#### LTI-040 <a href="#lti-040" id="lti-040"></a>

A Vendor **MUST** offer an LTI Admin UI enabling Technical support officers from Educator to set up an LTI connection with their LMS.
{% endhint %}

### Deep linking to simulation modules or tasks

Deep linking allows Educators to integrate simulation modules into an LMS. In the diagram this process is shown as _Plan simulation-based learning activities and search simulation modules_.

The Simulation trainer or Learner interacts with the Planner UI. The Learning activity planner service offers the required functionality to create, update or delete learning activities. The LTI discover service serves the Learning activity planner with LTI deep linking functionality. Via the LTI Deep Linking client a Deep Linking Request message is sent to the Simulation module Controller from the Vendor. This request is processed and a Deep Linking Response message is returned.

This Deep Linking Response message includes the URI that Learners can use to launch the simulation module or simulation task. The URI is added to the Learning activity.

{% hint style="success" %}
#### LTI-050 <a href="#lti-050" id="lti-050"></a>

A Vendor **SHOULD** offer simulation modules certified as Tool for LTI Deep Linking 2.0 (DL).
{% endhint %}

### Launch simulation modules or simulation tasks

LTI launch allows a Learner to launch a simulation module from the LMS without logging into each simulation module. In the diagram this process is shown as _Launch simulation module_.

The Learner interacts with the _Overview UI_. In this UI all relevant learning activities (including URI deep links) are shown. Whenever a Learner clicks on the URI, the LTI launcher service initiates the LTI launch protocol. The LTI 1.3 Launch client creates a Resource link launch request message and sends it to the LTI 1.3 Launch service from the Simulation module Controller from the Vendor.

The launch request is processed by the Access handler service from the Simulation module Controller. First of all, the Access handler verifies the registration of the LMS from the Educator (as required in the [initial setup](learning-tools-interoperability-lti.md#initial-setup-between-lms-and-vendor)). In addition, a Vendor could for example validate if the Educator is entitled to use the requested simulation module or simulation task.

The Access handler launches the simulation module for the Learner. For desktop simulation modules this in practice is a redirect to the web-based learning application offering the simulation modules. For XR simulation modules this requires an [XR device handover](xr-device-handover.md).

{% hint style="success" %}
#### LTI-060 <a href="#lti-060" id="lti-060"></a>

A Vendor **MUST** offer simulation modules certified as Tool for LTI 1.3.
{% endhint %}

{% hint style="success" %}
#### LTI-070 <a href="#lti-070" id="lti-070"></a>

An Educator **MUST** ensure its LMS sends the following message claims as part of the launch request:

* LTI mandatory [Message type claim](https://www.imsglobal.org/spec/lti/v1p3/#message-type-claim), [LTI Version claim](https://www.imsglobal.org/spec/lti/v1p3/#lti-version-claim), [LTI Deployment ID claim](https://www.imsglobal.org/spec/lti/v1p3/#lti-deployment-id-claim), [Target Link URI](https://www.imsglobal.org/spec/lti/v1p3/#target-link-uri), and [Resource link claim](https://www.imsglobal.org/spec/lti/v1p3/#resource-link-claim).
* LTI mandatory [User Identity claim](https://www.imsglobal.org/spec/lti/v1p3/#user-identity-claims) with only the `sub` attribute.
* LTI mandatory [Roles claim](https://www.imsglobal.org/spec/lti/v1p3/#roles-claim) supporting core roles from the [Role vocabularies](https://www.imsglobal.org/spec/lti/v1p3/#role-vocabularies).
* LTI optional [Context claim](https://www.imsglobal.org/spec/lti/v1p3/#context-claim) with `id` referring to the identifier of the registration of the Learner for the learning activity.
{% endhint %}

The Access handler is also responsible for session management. After an approval of a Launch request, a session is created for the Learner, Educator, and the simulation module (and optionally the simulation task). These session details are used later on to send results to the LMS or statements to the LRS.

### Post and view learning results

The Assignment & Grade services provide a way to create a gradebook column and post learning results (grades) associated with simulation modules. In the diagram this process is shown as _View learning result_.

The Simulation trainer or Learner interacts with the Gradebook UI. The Gradebook service from the LMS offers the AGS Line item service and the LTI Result service. Both APIs are available to the Vendor to post Learning results from the Simulation module Controller.

The Simulation module Controller receives a Learning result from the simulation module. The Result listener interface from the AGS Provider picks up the Learning result, stores it before sending, and finally sends it via the LTI AGS 2.0 Result client to the LMS.

{% hint style="info" %}
**NOTE: Learning result calculation logic intentionally not documented**

The diagram intentionally does not include any services involved in calculating learning results. This is the responsibility of the Vendor and can be performed within the Simulation module or in a backend service. The Vendor describes how the learning result is derived, and the Educator can set the threshold (see [Assessment](../curriculum/assessment.md)).
{% endhint %}

In order to send the Learning results to the LMS, the Vendor needs to receive details about the line items as part of the launch request. LTI prescribes the [Assignment and Grade service claim](https://www.imsglobal.org/spec/lti-ags/v2p0/#assignment-and-grade-service-claim) for this purpose.

{% hint style="success" %}
#### LTI-090 <a href="#lti-090" id="lti-090"></a>

A Vendor **SHOULD** offer simulation modules certified as Tool for LTI Assignment & Grade services 2.0.
{% endhint %}

{% hint style="success" %}
#### LTI-100 <a href="#lti-100" id="lti-100"></a>

A Vendor **SHOULD** implement a caching mechanism to send learning results at a later moment when the XR simulation module is run in offline mode.
{% endhint %}

{% hint style="success" %}
#### LTI-080 <a href="#lti-080" id="lti-080"></a>

An Educator **SHOULD** ensure its LMS includes the Assignment and Grade service claim in the launch request.
{% endhint %}

Not all Vendors will be able to implement LTI AGS. In order to support the use case of viewing learning results, each Vendor also offers a Report UI to Learners. In this Report UI, the Learning results from the simulation-based learning experience are shared.

{% hint style="success" %}
#### LTI-110 <a href="#lti-110" id="lti-110"></a>

A Vendor **MUST** offer a Report UI where Learners are able to view and download Learning results from a simulation-based learning experience.
{% endhint %}
