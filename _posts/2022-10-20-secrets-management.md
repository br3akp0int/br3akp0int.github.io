---
title: "SECRETS MANAGEMENT"
date: 2022-10-20
categories:
  - Security
tags:
  - application-secrets
  - secrets-manager
  - password-manager
  - application-security
  - secrets-management
  - data-security
  - vault
  - secrets-scanner
  - secrets-sprawl
  - password
---

**What are secrets?**

Most applications nowadays need to authenticate with other internal or third-party applications to work, and this is done using application secrets. An application secret is any piece of information that is used to authenticate or authorize an application to the back end. It is anything that you want to tightly control access to, such as keys, tokens, passwords or private certificates. As applications grow in size, they need more such secrets to function properly.

When you have application secrets hard coded within code or configuration files across the code base, then you have a problem called ‘*Secrets sprawl*’. The more prevalent this problem is, the greater is the attack surface of your application’s secrets. Exposure of these secrets to unauthorized people is just one aspect of the problem, albeit it is the most serious one. Another problem with secrets sprawl occurs when you need to rotate a secret. Assuming that you know all the locations within multiple codebases where the secret is being used, you will have to manually (most likely) replace the older secrets with the newer value. Finally, the act of rotating and revoking a secret, without downtime, itself becomes very tricky when secrets are strewn across the codebase. Finally, there have been numerous cases where private repositories on code hosting platforms like Github have accidentally gone public, exposing not just intellectual property but also the application secrets within them.

## Problem Statement

Publicly exposed code repositories can be a treasure trove of application secrets and is hence among the first places where attackers go to hunt. One such tool that is used by attackers is `shhgit`, which continuously scans for secrets within such repositories and lists them.

![shhgit scanning repositories](/assets/images/secrets-management/gitguardian.gif){: .img-shadow}

It’s no surprise hence, that in an exercise done by GitGuardian in 2021, it detected close to 6 million secrets, which is 2 times as much as was found in 2020.

![GitGuardian secrets sprawl report](/assets/images/secrets-management/gitguardian-report.png){: .img-shadow}

*Source: State of Secrets Sprawl Report- [GitGuardian State of Secrets Sprawl 2022](https://res.cloudinary.com/da8kiytlc/image/upload/v1646148528/GitGuardian_StateOfSecretsSprawl2022.pdf)*

Lack of controls and insecure handling of secrets in development environments has resulted in immense business impact for some organizations. This has even led to data breaches costing millions of dollars in financial/data loss and reputational damage. Figure below shows some of these incidents in the recent times:

![Recent secrets exposure incidents](/assets/images/secrets-management/Screenshot 2022-10-20 at 16.05.38.png){: .img-shadow}

## Key Considerations for a healthy Secrets Lifecycle

### Defining Secrets lifecycle

Every secret has at least 4 phases in its life-cycle: creation, storage, rotation & revocation. While typically it is storage that gets the most attention, the remaining phases are equally important from a security point of view. Let’s take the ‘creation’ phase for instance, this is when you decide the strength of a secret. So if it is a string password, then attributes such as length, complexity and lifetime are taken into consideration and a secret is created. But do you have a separate password policy for application passwords? Or is the standard user’s password policy re-used here? Since application secrets don’t need to be remembered by a human, they can be longer, more complex (truly random strings!) and rotated more frequently.

### Transferring Secrets

There are several places from where an application can pick up secrets to authenticate with other applications or services; while the most insecure way is to hardcode them into the codebase itself, the more common ways include injecting them while building artifacts or during deployment (as environment variables of pods). Embedding secrets within artifacts (*e.g. using Github Secrets or Jenkins Credentials*) is a bad practice since anybody with access to the artifact’s repository can also view and abuse those secrets. Similarly, embedding during deployment (*e.g. using Kubernetes Secrets: which when storing does not encrypt secrets by default or Ansible vault*) also exposes these secrets to anybody who has access to the workload orchestrator’s secret store.

The goal is to supply secrets as late in the pipeline as possible (shift right) to the application, so the risk of exposing them to unauthorized users is minimal. Ideally, an application should fetch secrets from a vault only during runtime and not before that. Without a secrets manager, the next best option is to use a secrets store that encrypts secrets and is closer to the deployment stage in the pipeline.

### Detecting Secrets

Apart from educating developers around not storing application secrets insecurely, there are some technical controls that can help. Secrets scanning tools are designed to detect/prevent application secrets from being checked-in. While some tools work as a pre-commit (or a pre-push) git hook and scan the commit `diff` for secrets as a preventive measure, others can be set up on the development pipeline to scan the code repo for secrets. The latter is a detective approach since your code repo would already have the secret checked-in.

Most, if not all, secret scanning tools use either regular expressions (regex) or entropy, to hunt for secrets. Obviously, the regex approach requires a good database of regex patterns for known secrets, including for any custom secrets that might be used in the codebases being scanned. This also calls for updating the set of regex patterns, for example, a new type of secret for a service.

Entropy based scanning uses an entropy score along with a predetermined length range of strings to hunt for secrets. This is a cause for a sizable chunk of false positives in the results. False positives in results is a major pain point for many users of secret scanners. While practically it is difficult to entirely eliminate them, they can definitely be reduced. When setting up a secret scanner, analyze the results and exclude some files or directories if required.

For example, a `package-lock.json` file typically contains several SHA integrity hashes which can lead to several findings by an entropy based scan.

When choosing/selecting a scanning tool for your organization, it helps to have a secret scanning tool with the following features:

- Detect common types of secrets (cloud keys, database connection strings, tokens for popular 3rd party services, private keys, etc.)
- Low degree of false negatives
- Integrable with the DevOps pipeline
- Verbose output to include location and number of occurrences
- Search through git’s commit history, comments, configuration files, etc.
- Allow customization to reduce known false positives

### Secrets Stores

A Secrets store is the most basic way of securely storing secrets. Broadly, they can be categorized based on the application’s platform, pipeline, deployment, etc.

Types of Secrets stores:

- CI/CD Pipeline
  - Github Secrets
  - Jenkins Credentials
- Orchestrator
  - Kubernetes Secrets
  - Ansible Vault
- Database

A Secrets manager is more than just a Secrets store, it has features that go beyond storing application secrets. Using multiple secret stores also requires them to be in sync with each other regularly, adding to the overhead.

### Why a Secrets Manager?

There are many reasons why a secrets manager is needed to store and manage application secrets. Using a “secrets store” only solves the storage aspect of this problem, versus a good “secrets manager” that handles the other facets, such as,

- Automatic secrets rotation
- Fine-grained access controls (for services or pods)
- Strong password recommendations
- Authentication linked with SSO / AD
- Audit and access logs
- Dynamic secrets
- and many more…

Automating the management of your secrets is the way to go in the long run. Check out the next part of this blog to discover more about the capabilities of Secrets Managers, how they make the entire process seamless and ways to increase adoption by for Product teams at scale.

*Ready for a Secrets Manager? In the next part, we will dive into types and challenges of Secrets manager and an approach to scaling it for your organization.*

*Authors: Sujoy Chakravarti, Neelu Tripathy*
