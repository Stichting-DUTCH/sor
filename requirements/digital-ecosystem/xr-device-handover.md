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

# XR device handover

The [conceptual design](conceptual-design.md) includes a 'DUTCH custom standard' enabling a Learner to transfer a session from a web browser to the XR simulation module on an XR device. This standard is required as XR simulation modules run on the XR device and the LTI launch of a simulation module is initiated from a different device (e.g. laptop, tablet, or phone).

{% include "../../.gitbook/includes/wip-xr-device-handoverthe-....md" %}

### Detailed design

The diagram below shows how the XR device handover could be implemented by Vendors.

<figure><img src="../../.gitbook/assets/xr_handover.png" alt=""><figcaption><p>Figure 1. Detailed design – XR device handover</p></figcaption></figure>

### Start XR simulation module and initiate session

The XR device handover is an action performed by the Learner after launching the simulation module in the LMS and before Learning in the XR simulation module. In the diagram this process is shown as _Start XR simulation module and initiate session_.

To serve the handover of the session from the device where the simulation was launched to the XR simulation module on the XR device, the Simulation module Controller has an XR Launcher application service. This service offers two interfaces: The XR Launcher UI and the XR Launcher API. The XR Launcher UI interacts with the Learner. The XR Launcher API is available to the XR simulation module on the XR device.

The Access handler of the Simulation module Controller does not redirect a Learner to a web-based simulation module after validating a launch request. Instead the Simulation module Controller shows the user the XR Launcher UI presenting a QR code. This QR code contains information for the XR simulation module on the XR device to access the XR Launcher API and retrieve the session details of the Learner for the simulation module or simulation task.

The XR simulation module in the diagram is served in this XR device handover protocol by the XR simulation module Plugin. This plugin has a Session Manager service that manages the handover of a session from the Simulation module Controller to the XR simulation module. This service has two interfaces: Session Manager UI and XR Launcher Client. The Session Manager UI allows a Learner to scan the QR code. The XR Launcher Client allows the Session Manager to interact with the XR Launcher API from the Simulation Module Controller.

{% hint style="success" %}
#### Requirement

#### <a href="#xr-010" id="xr-010">XR-010</a>

A Vendor **MUST** offer an XR device handover protocol to launch and initialise XR simulation modules.
{% endhint %}

### XR device handoff interaction flow

The diagram below shows an example sequence diagram in which a Learner hands over a session from the Simulation module Controller to the XR simulation module on the XR device.

```mermaid
sequenceDiagram
    autonumber
    
    actor Learner
    box Webbrowser
        participant LMS
        participant SCF as XR Launcher UI
    end
    box Vendor backend
        participant SCB as Simulation module<br>Controller
    end
    box XR simulation module (APK) on XR device
        participant XRP as XR<br>simulation module<br>Plugin
        participant XRM as XR<br>simulation module
    end

    Learner->>LMS: Launch simulation module
    LMS->>SCB: Sends LTI launch request
    SCB->>SCF: Show page and generate QR code
    SCF->>Learner: Show QR code<br>(`launchUrl`)
    Learner->>XRP: Start XR simulation module on XR device
    XRP->>Learner: Show session handover option to scan QR code
    Learner->>XRP: Scan QR code
    XRP->>SCF: Scan QR code
    XRP->>SCB: Retrieve launch details<br>at `launchUrl`
    SCB-->>XRP: Launch details<br>(`sessionUrl/sessionId`)
    opt Use Number used once to bind device to session
        SCB->>SCF: Update page with enter code
        XRP->>Learner: Show `number`
        Learner->>SCF: enter and submit `number`
        SCF->>SCB: register `number` for `sessionId`
        SCB->>SCB: store `number` for `sessionId`
        SCB->>XRP: Number registered (to listener)
    end
    XRP->>SCB: Retrieve session details<br>at `sessionUrl/sessionId`<br>(with `number`)
    opt
        SCB->>SCB: Validate `number` for `sessionId`
    end
    SCB-->>XRP: Session details
    SCB->>SCF: Update page with session launched
    XRP->>XRM: Initialise<br>simulation module<br>and simulation task<br>for Learner
```

The steps in this sequence diagram are:

* A Learner launches the simulation module using LTI Launch from the LMS (steps 1-2).
* Instead of redirecting a Learner into a web-based simulation module, the Simulation module Controller redirects the Learner to the XR Launcher UI and generates a QR code (step 3 and 4).
* The Learner sees the QR code and first starts up the XR simulation module on the XR device. (step 5).
* The Learner scans the QR code with the XR device and the XR simulation module Plugin processes the QR code and retrieves launch details from the Simulation module Controller (steps 6-10).

{% hint style="info" %}
**OPTION: Use 'number used once' (number) to increase level of assurance**

To increase the level of assurance of the authentication of the Learner, a number used once ('number') can optionally be used during this process. The 'number' is generated by the XR simulation module Plugin and entered in the XR Launcher UI. The Simulation module Controller binds the session data to this 'number'. The XR simulation module Plugin is only allowed to retrieve the session data with this 'number' (steps 11-18).
{% endhint %}

* The XR simulation module Plugin retrieves the session data from the Simulation module Controller (steps 17-20).
* After retrieving the session details, the XR simulation module Plugin can initialise the simulation module or simulation task for the Learner.
