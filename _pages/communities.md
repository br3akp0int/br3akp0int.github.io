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
review_boards:
  - org: "Black Hat Asia"
    logo: "/assets/images/logos/bh.jpeg"
    url: "https://blackhat.com/html/review-board-asia.html"
  - org: "Black Hat EU"
    logo: "/assets/images/logos/bh.jpeg"
    url: "https://blackhat.com/html/review-board-europe.html"
  - org: "BSides Singapore"
    logo: "/assets/images/logos/bsides-sgp.jpeg"
    url: "https://bsidessg.org/archive/bsidessg2022/"
  - org: "NullCon"
    logo: "/assets/images/logos/nullcon.jpeg"
    url: "https://nullcon.net/"
  - org: "Black Hat India"
    logo: "/assets/images/logos/bh-india.jpeg"
    url: "https://www.blackhat-india.com/briefings-review-board#Tripathy"
community_initiatives:
  - id: "black-hat-speaker-coaching"
    tag: "CFP & STAGE CRAFT // MENTORSHIP"
    title: "Black Hat Speaker Coaching"
    teaser: "/assets/images/communities/black-hat-speaker-coaching-teaser.png"
    url: "https://blackhat.com/html/speaker-coaches.html"
    excerpt: "Helping first-time and seasoned researchers turn raw technical findings and architecture war stories into crisp, high-signal conference submissions and stage deliveries without hype."

  - id: "null-open-security-community"
    tag: "OPEN SECURITY // PEER COLLECTIVE"
    title: "Null Open Security Community"
    teaser: "/assets/images/communities/null-open-security-community-teaser.png"
    url: "https://null.community/chapters/1-bangalore"
    excerpt: "Grassroots practitioner exchange built around open knowledge sharing, hands-on offensive/defensive tradecraft, local chapters, and mentoring newcomers into serious security engineering."

  - id: "social-engineering-village-nullcon"
    tag: "SOCIAL ENGINEERING & PHISHING WORKSHOP // NULLCON VILLAGE"
    title: "Social Engineering Village (NullCon)"
    teaser: "/assets/images/communities/nullcon-se-village-teaser.jpeg"
    url: "/communities/sevillage/" 
    excerpt: "Started India's first Ever Social Engg. Village. Hands-on exploration of pretexting, human persuasion, OSINT, and cognitive biases—examining how people and trust boundaries get manipulated in real operations and how to defend against it."

  - id: "w3cs"
    tag: "World Wide Women in Cyber Security"
    title: "World Wide Women in Cyber Securit (BSides Bangalore)"
    teaser: "/assets/images/communities/bsidesBlr-mentor-teaser.png"
    url: "https://www.linkedin.com/posts/bsidesbangalore_bsidesbangalore-acsc2026-appsec-activity-7475812139002396673-oxAq"
    excerpt: "Mentoring the next generation of women in Tech & security"

---

<aside class="sidebar__right sticky community-boards">
  {% include review-boards.html %}
</aside>



From mentoring speakers for premier stages to building alongside open security chapters and dissecting human-layer tradecraft at villages, community work keeps sharp ideas grounded in reality.

> Communities thrive when practitioners trade real scars, not slide-deck platitudes.

---

{% for item in page.community_initiatives %}
### [{{ item.title }}]({{ item.url }})
{: #{{ item.id }} }

{{ item.tag }}

[![{{ item.title }} teaser]({{ item.teaser }}){: .img-shadow .community-teaser}]({{ item.url }})

<p class="community-excerpt">{{ item.excerpt }}</p>

---
{% endfor %}

