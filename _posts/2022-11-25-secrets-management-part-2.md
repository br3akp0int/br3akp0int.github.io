---
title: "SECRETS MANAGEMENT PART 2"
date: 2022-11-25
categories:
  - Security
tags:
  - application-secrets
  - password-manager
  - secrets-manager
  - kubernetes-secrets
  - application-security
  - secrets-management
  - secure-storage
  - vault
  - secrets-sprawl
  - secrets-scanner
  - authentication
---

### Secrets Manager

[In part 1](/security/secrets-management/), we briefly looked at how a secrets manager is more than just a secrets store. The following are some important attributes of a good Secrets manager:

- **Automatic secrets rotation**: Rotation of secrets, if done manually and in a decentralized fashion, generally becomes very cumbersome. Secrets managers can be a boon for automatically rotating secrets when set up properly, since it takes a one-time effort to set up and very little overhead to keep it going.
- **Fine-grained access controls**: Most secret stores provide basic access controls that lack fine tuning capabilities. For instance, *Kubernetes Secrets* does not support the “*deny*” clause when defining access control policies.
- **Single source of truth**: Secrets managers are designed to be accessible by authorized applications and their components, making them the single source of truth for secrets. However, this also makes them a single point of failure and hence must be deployed in a high-availability mode.
- **Authentication supports multiple Identity providers**: Secrets managers today, come with a plethora of integrations for authentication & authorization frameworks such as *OpenID, Oauth, Active Directory, etc.* and can be easily adopted by organization/product teams within an enterprise.
- **Audit and access logs:** Tracking changes to application secrets, admin logins or privilege modifications is provided as a must have/bundled feature for any secrets manager today. A good secrets manager will capture detailed audit and access logs, in formats that are expected by popular log aggregators.
- **Encrypting secrets**: A secrets manager (or even a secrets store) must encrypt data at rest and in transit. While this seems obvious, it isn’t always the case. Take *Kubernetes Secrets* for instance, which by default only encodes secrets in base-64 format when storing them and does not encrypt them.

### Challenges with Secrets Managers today

While secrets managers have all these amazing benefits listed above, they can also be complex to manage. Using them may not be straightforward and often requires additional skill to set up and maintain. Then there is also the aspect of integrating with different application components, pipelines, etc.; which requires buy-in from other stakeholders. Depending on the sensitivity of the systems involved, this could be taken up as an investment or help with compliance controls that mandate strict data protection.

Another challenge is because almost all application secrets are concentrated in a secrets manager, it is crucial to harden it for security. This step is often overlooked, leaving organizations with a false sense of security. Most popular Secrets managers have comprehensive documentation available to achieve a sensible state of security. Additionally, there are multiple vendors available that can help with securely configuring them.

Finally, there is the problem of where applications store the key to access the secrets manager itself. This key should be injected as late as possible in the pipeline. Also, it helps to use the requesting component’s identity for authenticating with a secrets manager, like *AWS Identity* or service principal accounts. Another solution is to split the access key into two parts, transport them via different channels (one half via CI and the other via CD) and they come together only at deployment.

### Types of Secrets Managers

Secrets managers can be broadly categorized based on their hosting platform, such as:

- Cloud provider
  - AWS Secrets Manager
  - Azure Key Vault
  - GCP Secret Manager
- Hybrid (on prem + cloud)
  - Hashicorp Vault
- Vault-as-a-service
  - A keyless vault
  - Hashicorp Vault Platform
- Hardware based
  - Hardware Security Module (HSM)

### What to choose?

Although there are many kinds of secrets managers available today, you may need to be careful when choosing one for your organization. Once established, it should be convenient for teams to adopt so that it does not affect the time to market for your deliveries.

Secrets Managers come in all flavors such as cloud native, cloud agnostic and even as SaaS options. Consider where your deliveries take place (cloud or on-prem) and look at your compliance requirements(e.g does it affect regulatory requirements when managing secrets from SaaS providers). Secondly, reflect on your current and/or planned network architecture. Are you on a mono or multi cloud set up? In this case, you may opt for a cloud agnostic Secrets Manager.

Licensing and support models for the Secrets managers play a major role in dealing with practical challenges. The pricing needs to be in your budget depending on the size of teams you want the Secrets manager to support. If your DevOps team is more comfortable with cloud, they may be more inclined towards a cloud native solution for Secrets manager.

Lastly, ensure you have done some research on the integrations that your Secrets manager may require with your existing Identity Provider, application components, products and so on, so that it can smoothly get the ball rolling without disrupting delivery.

### Scaling adoption in your Organization

Once you have determined the above considerations for your product teams, define them in a way that can be easily understood by multiple teams. It is necessary to have a simple process to ensure that Secrets Manager adoption is implemented for every environment (prod and non-prod).

Some baseline to ease the process could be to have ACL templates created for the default set up which could then be adopted seamlessly by numerous teams. Define SOPs for administration of the Secrets manager, for e.g., management of users/components, network isolation, etc. Finally tie it all up to your access control and sensitive data storage policies wherever required.

### Secrets Management beyond Secrets Managers

While a Secrets manager is a good idea for handling secrets securely in your organization, there is a need for clear and practical policies about generating and rotating secrets that will be implemented using the secrets manager. Some of which are,

**Password Policy:** Define acceptable patterns for creating application secrets. Come up with clear guidelines for attributes such as length of the secret, allowed charsets & complexity, frequency, etc. Provide other conditional requirements such as position of the characters, no dictionary words, not previously used and so on. This password policy should be configurable at the time of secret generation and can be more stringent than the one used for human credentials.

**Rotation Policy**: One of the key attributes of an application secret is its validity period or expiry. Having an expiry for the secret means less exposure and hence a reduced attack surface. It also leads to reducing the blast radius. A smaller rotation period ensures that it is not susceptible to brute-force attacks. Alternately, in the event of a compromise, it also brings down the extent of damage and how long the attacker will be able to reuse the secret to access the target system. Hence, secrets must be rotated to a new value post its expiry.

You should keep the above factors in mind when defining the rotation period of an application secret. Additionally, consider compliance or other regulatory requirements as well. For e.g., production environments can have a rotation period of 6 months or less and lower environments can have rotation frequencies of up to 2 years.

**Revocation**: In the event that a secret has been checked-in, the policy should also define the time duration within which the secret needs to be revoked from the systems it is being used in.

**Distribution**: Many times teams may have some controls in place for scanning or managing secrets. However, there may be other channels by which secrets get leaked. This often happens when teams start sharing the application secrets over chat, *Slack*, other messaging channels, emails, shared drives and so on. Such insecure practices make it more difficult to detect, mitigate and increase the attack surface. The idea is to share secrets securely only with authorized individuals and use tools such as password managers to do so.

*While we talk about all these controls that significantly help reduce the chances of your secrets falling into the wrong hands, there needs to be a paradigm shift in our handling of sensitive data in general and secrets in particular. Organizations need to invest in facilitating critical thinking amongst development teams and bring about this cultural shift to ensure security beyond compliance.*

*Authors: Sujoy Chakravarti, Neelu Tripathy*
