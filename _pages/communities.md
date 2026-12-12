---
title: "Communities"
permalink: /communities/
layout: single
author_profile: true
tags:
  - communities
  - mentorship
  - open-security
  - speaker-coaching
community_initiatives:
  - id: "black-hat-speaker-coaching"
    tag: "CFP & STAGE CRAFT // MENTORSHIP"
    title: "Black Hat Speaker Coaching"
    teaser: "/assets/images/communities/black-hat-speaker-coaching-teaser.png"
    url: "https://blackhat.com/html/speaker-coaches.html"
    excerpt: "Helping first-time and seasoned researchers turn raw technical findings and architecture war stories into crisp, high-signal conference submissions and stage deliveries without hype."
    primary_label: "Request Coaching"
    primary_url: "/advisory/#start-a-conversation"
    secondary_label: "Speaking & Boards"
    secondary_url: "/speaking/"

  - id: "null-open-security-community"
    tag: "OPEN SECURITY // PEER COLLECTIVE"
    title: "Null Open Security Community"
    teaser: "/assets/images/communities/null-open-security-community-teaser.jpg"
    url: "https://null.community/chapters/1-bangalore"
    excerpt: "Grassroots practitioner exchange built around open knowledge sharing, hands-on offensive/defensive tradecraft, local chapters, and mentoring newcomers into serious security engineering."
    primary_label: "Explore Writing"
    primary_url: "/blog/"
    secondary_label: "Breakpoint Podcast"
    secondary_url: "/podcast/"

  - id: "social-engineering-village-nullcon"
    tag: "HUMAN TRADECRAFT // NULLCON VILLAGE"
    title: "Social Engineering Village (NullCon)"
    teaser: "/assets/images/communities/nullcon-se-village-teaser.jpeg"
    url: "https://nullcon.net/talk/at-wits-end-social-engineering-man-the-machine-or-social-engineering-village/"
    excerpt: "Hands-on exploration of pretexting, human persuasion, OSINT, and cognitive biases—examining how people and trust boundaries get manipulated in real operations and how to defend against it."
    primary_label: "View Past Talks"
    primary_url: "/speaking/"
    secondary_label: "Get in Touch"
    secondary_url: "/advisory/#start-a-conversation"

  - id: "w3cs"
    tag: "World Wide Women in Cyber Security"
    title: "World Wide Women in Cyber Securit (BSides Bangalore)"
    teaser: "/assets/images/communities/bsidesBlr-mentor-teaser.jpeg"
    url: "https://www.linkedin.com/posts/bsidesbangalore_bsidesbangalore-acsc2026-appsec-activity-7475812139002396673-oxAq"
    excerpt: "Mentoring the next generation of women in Tech & security"
    primary_label: "View Past Talks"
    primary_url: "/speaking/"
    secondary_label: "Get in Touch"
    secondary_url: "/advisory/#start-a-conversation"
---

`>_ ROOT@COMMUNITIES:~$ ./signal_check.sh --mode=peer-to-peer`

> Communities thrive when practitioners trade real scars, not slide-deck platitudes.

From mentoring speakers for premier stages to building alongside open security chapters and dissecting human-layer tradecraft at villages, community work keeps sharp ideas grounded in reality.

---

{% for item in page.community_initiatives %}
### [{{ item.title }}]({{ item.url }})
{: #{{ item.id }} }

`{{ item.tag }}`

![{{ item.title }} teaser]({{ item.teaser }}){: .img-shadow .community-teaser}

{{ item.excerpt }}

[{{ item.primary_label }} →]({{ item.primary_url }}) · [{{ item.secondary_label }}]({{ item.secondary_url }})

---
{% endfor %}