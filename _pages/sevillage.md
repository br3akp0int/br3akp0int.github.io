---
title: "Social Engineering Village"
permalink: /communities/sevillage/
layout: single
author_profile: true
highlights:
  - kicker: "ORIGIN"
    title: "India's first Social Engineering Village"
    text: "A NullCon village built for the human layer of security. For years it was the room where pretexting, persuasion, and trust failures were practiced in the open, not left as a slide."
  - kicker: "LIVE ROOMS"
    title: "Pretexting and phishing, on the floor"
    text: "Workshops put a pretext, a phish, and a conversation in front of people. The point was to feel how fast a story gets someone to comply, then take that apart."
  - kicker: "OSINT"
    title: "What the target already gave away"
    text: "Open sources, public profiles, and small personal details became the raw material for a believable approach. The village treated that research as part of the attack, not a side note."
  - kicker: "DEFENSE"
    title: "Trust boundaries you can actually test"
    text: "The same exercises were used to spot the bias, the rushed approval, and the process that lets a person through. Offense was the way in. The takeaway was how to defend the human path."

sevillage:
  - kicker: "SE VILLAGE 2016"
    title: "Survival of the Phishiest"
    text: "SE Village  "
    image: "/assets/images/communities/phishiest.png"
    url: "https://nullcon.net/talk/at-wits-end-social-engineering-man-the-machine-or-social-engineering-village/"
  - kicker: "SE VILLAGE 2017"
    title: "Hacking the Human Stack"
    text: "SE Village  "
    image: "/assets/images/communities/human-stack.png"
    url: "https://nullcon.net/talk/social-engineering-village-2/"
  - kicker: "SE VILLAGE 2018"
    title: "At Wit's End - Social Engineering Man & The Machine"
    text: "SE Village: At Wit's End - Social Engineering Man & The Machine "
    image: "/assets/images/communities/wits-end.png"
    url: "https://nullcon.net/talk/at-wits-end-social-engineering-man-the-machine-or-social-engineering-village/"
---

![Participants in the Social Engineering Village at NullCon](/assets/images/communities/communities-sevillage-banner.png){: .sev-banner}

<div class="sev-intro" markdown="1">
<span class="sev-kicker">&gt;_ NULLCON // SOCIAL ENGINEERING VILLAGE</span>

*I started India's first Social Engineering Village and ran it for years at NullCon. It was a hands-on room for pretexting, persuasion, OSINT, and the cognitive biases that move people across a trust boundary.*
</div>

<div class="sev-grid">
  {% for item in page.highlights %}
  <article class="sev-card">
    <span class="sev-kicker">{{ item.kicker }}</span>
    <h2>{{ item.title }}</h2>
    <p>{{ item.text }}</p>
  </article>
  {% endfor %}
</div>

 
Social Engineering Village was an event to understand and apply hands-on the techniques of Social Engineering and was aimed towards security enthusiasts and professionals alike. <br>

{: .sev-close}

## SE VILLAGE || NOSTALGIA

The Social Engineering Village at NullCon ran for three years, from 2016 to 2018. Here are some artifacts capturing all the fun the community had at the village.

<div class="sev-grid">
  {% for item in page.sevillage %}
  <article class="sev-card">
    <span class="sev-kicker">
      {% if item.url %}
      <a href="{{ item.url }}">
      {% endif %}
      {% if item.image %}
      <img src="{{ item.image | relative_url }}" alt="{{ item.kicker }}">
      {% endif %}
      {{ item.kicker }}
      {% if item.url %}
      </a>
      {% endif %}
    </span>
    <h2>{{ item.title }}</h2>
    <p>{{ item.text }}</p>
  </article>
  {% endfor %}
</div>


The Village would consist of various challenges that cover all major attributes that Social Engineering involves today. Participants were given a target and set of required flags and allowed to use their systems and resources to perform extensive reconnaissance on the target. This was followed by live calls and physical pen testing challenges to obtain the final set of flags(in SE Village labs). Hence, it was a complete workshop for Social Engineering with exciting hands-on flag capture techniques for participants to exploit and win. Best team submitting maximum flags were announced winners.

NullCon's record of the talk is on [nullcon.net](https://nullcon.net/talk/at-wits-end-social-engineering-man-the-machine-or-social-engineering-village/).