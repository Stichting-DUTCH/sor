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

# Simulation-based learning experience flow

In this section, [UC4. Access and use simulation modules](../../appendices/use-cases.md#uc4.-accessing-and-using-simulation-learning-tools) is further detailed into an interaction flow.&#x20;

The prerequisites for this flow are:

* The Simulation module is registered and deployed in the LMS
* The LMS is registered at the Simulation module Controller of the Vendor.
* The LMS is able to launch the Simulation module via an LTI Launch.
* The Simulation module Controller is technically connected to the LRS.

The diagram below shows a sequence diagram in which all steps within the flow are shown. The flow also consists of optional and alternative steps.

```mermaid
sequenceDiagram
    autonumber
    box Educator 1/2
        actor Learner
        participant LMS
    end
    
    box Vendor
        participant SM as Simulation module
        participant SMC as Simulation module<br>Controller
    end

    box Educator 2/2
        participant LRS
    end

    Learner->>LMS: Browses learning activities
    Learner->>LMS: Selects learning activity
    Learner->>LMS: Selects Tool
    LMS->>LMS: Lookup launch settings for Simulation module
    LMS->>SMC: Sends LTI launch request
    SMC->>SMC: Validate registration for LMS

    opt Validate entitlements
        SMC->>SMC: Validate entitlements for Educator and/or Learner
    end
    
    alt Launch Desktop simulation module
        SMC->>SM: Launch simulation module for Learner
    end

    alt Handover to XR simulation module
        SMC->>Learner: Handover session to XR device
        Learner->>SM: Handover session to XR launcher
        SM->>SMC: retrieve session
        SMC-->>SM: session
    end
    
    opt xAPI statements
        SMC->>LRS: Sends `Launched` statement
    end
    
    SM->>SM: Initialise simulation module for Learner
    SM->>SMC: Sends `Initialised` event

    opt xAPI statements
        SMC->>LRS: Sends `Initialised` statement
    end
    
    SM->>Learner: Presents simulation-based learning experience
    Learner->>SM: Interacts with simulation-based learning experience
    
    opt xAPI statements
        SM->>SMC: Sends `Progress` event
        SMC->>LRS: Sends `Progress` statement
    end
    
    Learner->>SM: Completes simulation-based learning experience
    SM->>SMC: Sends `Completed` event
    
    opt xAPI statements
        SMC->>LRS: Sends `Completed` statement
    end

    opt Send Learning result
        SM->>SMC: Sends Learning result
        SMC->>LMS: Send Learning result
    end
```

The sequence diagram above specifies the flow and consists of the following steps:

* A Learner browses all (planned) learning activities, selects a learning activity and launches the simulation module from the LMS (steps 1-3).
* The LMS sends an LTI Launch request (see [LTI](learning-tools-interoperability-lti.md#launch-simulation-modules-or-simulation-tasks)) to the Simulation module Controller of the Vendor (steps 4 and 5).
* The Simulation module Controller receives the LTI launch request, inspects the Launch details and validates the registration of the LMS.

{% hint style="info" %}
**OPTION: Validate entitlements**

The Simulation module Controller validates if the Educator (and/or the Learner) are entitled to access the requested Simulation module.
{% endhint %}

* The Simulation module Controller launches the desktop simulation module for the Learner.

{% hint style="info" %}
**ALTERNATIVE: Device handover to XR simulation module on XR device**

This requires a cross-device launch mechanism (see [XR device handover](xr-device-handover.md)) where the Simulation module Controller hands over the session details to the XR simulation module on the XR device of the Learner (steps 9-12).
{% endhint %}

* The Simulation module initialises the simulation module or simulation task and presents it to the Learner (steps 14, 15, and 17).
* The Learner interacts with the simulation-based learning experience and completes it (steps 21 and 22).

{% hint style="info" %}
**OPTION: Send xAPI statements to the LRS**

During the interaction of a Learner with a simulation module, several xAPI statements (see [Experience API](experience-api-xapi.md)) could be sent to the LRS:

* `Launched`, `Initialized`, and `Completed` statements about the simulation module.
* Progress statements about simulation tasks.
* Result statements about performance objectives and key decision moments (see [Learning analytics](../curriculum/learning-analytics.md#breakdown-of-simulation-module-into-a-hierarchy-of-activities)).
{% endhint %}

{% hint style="info" %}
**OPTION: Send Learning results to the LMS with LTI AGS**

After the completion of the simulation-based learning experience the Simulation module Controller could send a Learning result to the gradebook of the LMS using the LTI Assignment & Grade services (see [LTI AGS](learning-tools-interoperability-lti.md#post-and-view-learning-results)).
{% endhint %}
