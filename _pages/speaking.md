---
title: "Speaking & Briefings"
layout: single
permalink: /speaking/
author_profile: true
classes: wide
toc: true
toc_label: "FEATURED TALKS"
featured_talks:
  - image_path: /assets/images/speaking/blackhat-locknote.jpg
    alt: "AI & Agentic Security Research Gaps"
    title: "Black Hat India Locknote Panel"
    excerpt: "Locknote Panel — Evaluating offensive and defensive frontiers in autonomous systems."
    url: "https://www.youtube.com/playlist?list=PLb88Tr199C_A"
    btn_label: "Watch Session"
    btn_class: "btn--primary"
  - image_path: /assets/images/speaking/golden-image-talk.jpg
    alt: "Black Hat Asia 2026 | Beyond the Golden Image: A Self-Healing Image Supply Chain"
    title: "Beyond the Golden Image: Self-Healing Image Supply Chain"
    excerpt: "Technical Briefing — Image build provenance and automated drift remediation."
    url: "/speaking/#golden-image"
    btn_label: "Watch Session"
    btn_class: "btn--primary"
  - image_path: /assets/images/speaking/DevSecCon24-NT.png
    alt: "Going Full Throttle - Securing Agile Development At Scale"
    title: "Going Full Throttle - Securing Agile Development At Scale"
    excerpt: "Keynote: Going Full Throttle - Securing Agile Development At Scale by  Neelu Tripathy"
    url: "https://youtu.be/ODlbDtRcCxM"
    btn_label: "Watch Session"
    btn_class: "btn--primary"
other_talks:
  - id: "black-hat-india-2026-locknote"
    year: "2026"
    event: "Black Hat India"
    title: "Black Hat Locknote"
    excerpt: "Locknote Panel — Conclusions & Key Takeaways from Black Hat India 2026. Evaluating offensive and defensive frontiers in autonomous systems"
    url: "https://www.blackhat-india.com/briefings-schedule#locknote-conclusions--key-takeaways-from-black-hat-india-2026-50027"
  - id: "beyond-golden-image"
    year: "2026"
    event: "Black Hat Asia"
    title: "Beyond the Golden Image: Self-Healing Image Supply Chain"
    excerpt: "Technical Briefing — Image build provenance and automated drift remediation."
    url: "https://blackhat.com/archive/asia/2026/briefings/schedule/#beyond-the-golden-image-a-self-healing-image-supply-chain-52380"
    pdf: "/assets/talks/BHAS26-BeyondTheGoldenImage.pdf"
  - id: "social-engg-village"
    year: "2025"
    event: "Social Engineering Village"
    title: "Social Engineering Workshop "
    excerpt: "Social Engineering Village session, talks and competition"
    url: "/communities/sevillage/"
---

{% include feature_row id="featured_talks" %}

<div id="golden-image" class="session-player" hidden></div>

<script>
document.addEventListener("click", function (event) {
  var link = event.target.closest("a[href$='#golden-image']");
  if (!link) return;
  event.preventDefault();

  var player = document.getElementById("golden-image");
  player.hidden = false;
  if (!player.querySelector("iframe")) {
    player.innerHTML = '<iframe src="https://www.youtube.com/embed/ueG0ynK0I7A?autoplay=1" title="Black Hat Asia 2026 | Beyond the Golden Image: A Self-Healing Image Supply Chain" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>';
  }
  player.scrollIntoView({ behavior: "smooth", block: "start" });
});
</script>

## Other Technical Talks

<div class="talk-list">
{% for talk in page.other_talks %}
  <article class="talk-entry" id="{{ talk.id | default: talk.title | slugify }}">
    <p class="talk-meta">{{ talk.year }} — {{ talk.event }}</p>
    <h3>{{ talk.title }}</h3>
    <p>{{ talk.excerpt }}</p>
    <p class="talk-actions">
      <a class="btn btn--primary" href="{{ talk.url }}">Session Details</a>
      {% if talk.pdf %}
      <a class="btn btn--primary" href="{{ talk.pdf | relative_url }}">Slides</a>
      {% endif %}
    </p>
  </article>
{% endfor %}
</div>