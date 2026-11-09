---
title: 'WIP: Analytics endpoint ser...'
---

{% hint style="danger" icon="person-digging" %}
**WIP: Analytics endpoint service claim**

_Solution 1: Extension: Analytics endpoint claim in each Launch request_

The draft [Caliper Analytics Connector Service](https://standards.1edtech.org/lti/specifications/services/caliper_connector/lti-spec-caliper) realised the same functionality integrating LTI and CALIPER (the analytics standard from 1EdTech). It specifies a `caliper-endpoint-services` claim to send all relevant details about the Caliper Connector Service an Educator offers.

We propose to use the same specification to communicate details about the xAPI Connector Service from the LRS of the Educator to the Vendor. A Vendor needs to know the following to elements:

* `endpoint_url` : the `/statements` endpoint of the LRS.
* `token_url` : the endpoint to request an Access Token.
* `scopes` : the scopes required to create, read, update, and delete statements.
* `registration_id` : the `id` of the registration to be included in the statement.

These attributes are communicated as an [extension claim](https://www.imsglobal.org/spec/lti/v1p3/#vendor-specific-extension-claims):

```
{
  "https://www.dutch.technology/sor/claim/analytics-endpoint-service": {
     "endpoint_url": "https://example.edu/lti/xapi-statements-endpoint",
     "token_url": "https://example.edu/lti/token",
     "scopes": ["read-statements", "write-statements"],
     "registration_id": "urn:uuid:1c519ff7-3dfa-4764-be48-d2fb35a2925a",
  }
}
```

_Solution 2: Out-of-band registration of endpoint and additional Context claim_

An alternative solution is to share the `endpoint_url`,  `token_url`, and `scopes` out-of-band during the initial setup. The `registration_id` is already part of the Context claim included in the LTI launch request (see [LTI launch simulation modules or tasks](../../requirements/digital-ecosystem/learning-tools-interoperability-lti.md#launch-simulation-modules-or-simulation-tasks)).
{% endhint %}
