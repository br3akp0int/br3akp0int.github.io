---
title: "Reconnaissance"
date: 2013-07-29
categories:
  - Security
tags:
  - reconnaissance
  - offensive-security
  - threat-modeling
  - attack-surface
---

Every security assessment, red team engagement, and real-world intrusion begins long before an exploit is fired. It starts with **reconnaissance**, the systematic process of discovering, enumerating, and mapping an organization's external footprint, infrastructure, technologies, and human surface.

Whether you are defending a cloud estate or evaluating an application's resilience, reconnaissance answers a foundational architectural question: *What actually exists on the internet under our name, and how does it talk?*

---

## Why Reconnaissance Matters (For Both Attackers and Defenders)

From an offensive perspective, reconnaissance removes guesswork. Instead of blindly spraying payloads against a hardened edge, an adversary looks for forgotten staging servers, exposed S3 buckets, leaked credentials in public repositories, or unpatched third-party acquisitions.

From a defensive and architectural perspective, continuous reconnaissance is the antidote to **shadow IT and asset drift**:

* **Eliminating blind spots:** You cannot patch, monitor, or enforce invariants on an asset you do not know you own.
* **Validating blast radius:** Recon reveals what an external observer can infer about your internal stack, such as identity providers, CI/CD pipelines, cloud regions, and vendor dependencies.
* **Prioritizing remediation:** Identifying exposed administrative interfaces or legacy TLS endpoints lets engineering teams fix structural exposure before attackers weaponize it.

---

## Types of Reconnaissance

Security practitioners generally divide reconnaissance into two operational modes based on direct interaction with target infrastructure.

| Dimension | Passive Reconnaissance | Active Reconnaissance |
| :--- | :--- | :--- |
| **Definition** | Gathering intelligence from third-party datasets, public registries, and cached sources without sending traffic to the target. | Directly probing target systems, resolving live DNS records, banner grabbing, and scanning ports or endpoints. |
| **Visibility to Target** | Zero direct logs on target infrastructure (stealthy). | Generates firewall, WAF, DNS, and IDS/IPS telemetry. |
| **Primary Sources** | Certificate Transparency (CT) logs, WHOIS/ASN registries, Shodan/Censys, GitHub, job postings, DNS archives. | `nmap`, `httpx`, `dnsx`, `ffuf`, active TLS handshakes, HTTP header probing. |
| **Best Use Case** | Initial scope discovery, supplier mapping, continuous attack surface monitoring. | Verifying live hosts, identifying running service versions, testing firewall egress/ingress rules. |

In practice, effective reconnaissance flows **from passive to active**: build a high-confidence inventory passively first, then actively verify only the assets inside your authorized scope.

---

## Hands-On: A Safe 10-Minute Recon Workflow

You can practice the exact mechanics of modern reconnaissance safely against your own domain or authorized bug-bounty targets using standard CLI tools.

> **Authorization Check:** Only run active probes (`httpx`, `nmap`, directory fuzzing) against domains you own or hold explicit written permission to test. Passive queries against Certificate Transparency logs and public DNS are safe to run on any public domain.

### Step 1: Discover Subdomains via Certificate Transparency (Passive)
Every publicly trusted TLS certificate is recorded in append-only Certificate Transparency (CT) logs. Querying `crt.sh` reveals historical and active subdomains without touching the target's servers:

```bash
curl -s "https://crt.sh/?q=%25.example.com&output=json" \
  | jq -r '.[].name_value' \
  | sed 's/\*\.//g' \
  | sort -u > subdomains.txt

wc -l subdomains.txt
```

What to look for: Subdomains naming internal environments (dev-, staging-, uat-, jenkins-, vpn-) or acquired brands that may sit outside your primary WAF policy.
Step 2: Check DNS Hygiene and Cloud Ownership (Passive)

Inspect TXT, MX, and NS records to map third-party SaaS integrations, email security posture, and cloud hosting providers:

```
dig +short example.com TXT
dig +short example.com MX
dig +short example.com NS

```
What to look for:

    Verification tokens (google-site-verification=, atlassian-domain-verification=, MS=) that expose the target's internal SaaS stack.

    Misconfigured SPF/DMARC records (~all or missing p=reject) that indicate spoofing exposure.

    CNAME records pointing to unclaimed cloud services (potential subdomain takeover vectors).

Step 3: Probe Live Web Services & Tech Stacks (Active)

Once you have a list of candidate subdomains on a domain you own, use ProjectDiscovery's httpx to filter out dead DNS entries and fingerprint live HTTP services:

```
cat subdomains.txt | httpx -silent -status-code -title -tech-detect -ip

```

What to look for:

    Non-standard ports (8080, 8443, 9000) serving admin consoles or debug dashboards.

    Disparate tech stacks (e.g., an outdated PHP or Tomcat instance sitting alongside modern Go/Node microservices).

    403 Forbidden or 401 Unauthorized responses on high-value internal hostnames.

Step 4: Inspect TLS Certificates & Subject Alternative Names (Active)

Grabbing the live certificate from an endpoint often uncovers sibling domains bundled inside the Subject Alternative Name (SAN) field:

```
echo | openssl s_client -servername example.com -connect example.com:443 2>/dev/null \
  | openssl x509 -noout -issuer -dates -ext subjectAltName
```

What to look for: Multi-domain certificates that bridge production domains with internal appliances, partner portals, or regional infrastructure.
Turning Recon into a Defensive Habit

Reconnaissance is not a one-off checklist item at the start of a penetration test, it is a continuous feedback loop. Running this exact pipeline on a weekly schedule against your own domains, diffing subdomains.txt against last week's baseline, and alerting on newly exposed ports or certificates turns offensive tradecraft into an automated architectural invariant.

<span><b><span>Hey All</span></b></span><br />
<span><b><span>This is a Beginners' blog to learn and share information security and whateva comes with it!</span></b></span>

