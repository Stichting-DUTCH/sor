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

# Thin Common Cartridge

The [conceptual design](conceptual-design.md) builds upon the capabilities of [Common Cartridge](https://www.1edtech.org/standards/cc) to allow Educators to import metadata about simulation modules into a Simulation Module Directory or the Curriculum Information System.

### Detailed design

The diagram below shows how Thin Common Cartridge is used to import simulation module metadata into applications from the Educator. In this SoR we use Thin Common Cartridge as all simulation modules and simulation tasks are launched with LTI resource links.

<figure><img src="../../.gitbook/assets/tcc.png" alt=""><figcaption><p>Figure 1. Detailed design – Thin Common Cartridge</p></figcaption></figure>

### Register and update simulation module metadata

Simulation module metadata is provided by the Vendor. In the diagram this process is shown as _Register and update simulation module metadata_.

An Editor from the Vendor is responsible for the process of registering and updating simulation module metadata. This Editor is served by a Simulation module Metadata Integration application component. This component has a Metadata editor service responsible for registering the metadata and offering the Metadata editor UI to the Editor. The Thin Common Cartridge exporter service is responsible for transforming the metadata into a Thin Common Cartridge XML file.

{% hint style="warning" icon="star" %}
**EXAMPLE: Thin Common Cartridge editor**

For Vendors offering a limited number of simulation modules a simple XML file editor suffices. The Thin Common Cartridge file is an XML file.
{% endhint %}

{% hint style="success" %}
#### TCC-010 <a href="#tcc-010" id="tcc-010"></a>

A Vendor **MUST** offer metadata about their simulation modules in a validated Thin Common Cartridge 1.3 XML format.
{% endhint %}

{% hint style="success" %}
#### TCC-020 <a href="#tcc-020" id="tcc-020"></a>

A Vendor **MUST** include all simulation modules as [Learning Tools Interoperability (LTI) Content Type](https://www.imsglobal.org/cc/ccv1p3/imscc_Implementation-v1p3.html#toc-45).
{% endhint %}

{% hint style="success" %}
#### TCC-030 <a href="#tcc-030" id="tcc-030"></a>

A Vendor **SHOULD** include all simulation tasks as [Learning Tools Interoperability (LTI) Content Type](https://www.imsglobal.org/cc/ccv1p3/imscc_Implementation-v1p3.html#toc-45).
{% endhint %}

{% hint style="warning" icon="star" %}
**EXAMPLE: Thin Common Cartridge validator**

1EdTech offers a [Thin CC validator](https://www.1edtech.org/standards/cc) in its members section to verify if an XML file adheres to the standard.
{% endhint %}

### Import simulation module metadata

The Thin Common Cartridge file from the Vendor can be imported into the applications of the Educator. In the diagram this process is shown as _Import simulation module metadata._

A Learning material coordinator is assigned the task to import the metadata into the applications of the Educator. Alternatively also a Technical support officer could perform this task.

After importing the metadata, an Educator can use this data to explore and compare simulation modules or to include simulation modules into the design of courses and/or learning activities.

{% hint style="success" %}
#### TCC-040 <a href="#tcc-040" id="tcc-040"></a>

An Educator **MUST** ensure its applications are able to import Thin Common Cartridge 1.3 XML files to import simulation module metadata.
{% endhint %}

### Mandatory and optional simulation module metadata

The actual metadata for simulation modules is determined based on the requirements within the Curriculum section of this SoR. Metadata serves different use cases and is critical for Educators to integrate simulation modules into the educational design of the curriculum and the learning operations.

{% include "../../.gitbook/includes/wip-define-mandatory-and-o....md" %}
