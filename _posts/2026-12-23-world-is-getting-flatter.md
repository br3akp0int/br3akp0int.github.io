---
title: "WORLD IS GETTING FLATTER"
excerpt: "How AI Leveled the CyberSecurity Playing Field"
date: 2026-12-23
categories:
  - Perspectives
tags:
  - ai
  - ai-security
  - cybersecurity
  - social-engineering
  - exploit-development
  - threat-intelligence
  - supply-chain
  - offensive-security
---

![world getting flatter](/assets/images/world-is-getting-flatter/flatter-ink.png){: .img-shadow}

Right now, it seems like it happened a long time ago. It was a time when something was brewing in every global circle, whether political, geographical, or technological. Hypertext made its mark, and suddenly, almost out of nowhere, the Internet was here. And this was decades ago.

Even with the then dumb devices, we had a lot of fun: all-nighters for the phreakers, blue boxes, wardialing the hell out of networks, decorating our bulletin boards with `l33tspeak`, trading warez, and revelling in IRC wars. We twisted and turned the devices to get our way in and out. And this was with not-so-intelligent systems.

![hacker nostalgia](/assets/images/world-is-getting-flatter/nostalgia.png){: .img-shadow}

We did see the advent of modern technology meanwhile, like the computer, modern OSes, and better chips, but they were all like waves in a sea that was still emerging. Now I think, what we are seeing will change our understanding of who we are.

AI has flattened the level playing field, and with it the threat landscape. It has suddenly brought everybody onto the same plane: the hacker, the CISO, the engineer, the script kiddie (we used to call them bored teenagers), and the unsuspecting common man.

*Cyber Security is truly not the same anymore.*

## Death of the "Broken English"

Let’s start with the simplest of all: Social Engineering. Decades ago, you had to be careful about a ton of things. Every pretext involved a lot of manual research, and you cross-checked each email a few times before sending it to the target. In social engineering, you truly lived only once: you had one chance and had to make it your everything. Now the barrier to writing perfect emails has been completely removed. As an aware individual (victim), you can no longer flag an email or a call as suspicious just because of a typo, because there are none!

## Democratized Exploit Development

Back then, when I had my stint with exploit development, I watched it up close, and I realised why there were so few researchers in this space. It took days of reading documentation and debugging just to explore the vulnerable attack surface of a complex C/C++ library or package, and finding good memory corruption issues was a long road. Even when a patch was released, we had to diff the whole code to understand what had really changed and where the gaps were, in order to find a subsequent exploit. To put it simply, it is much easier today to convert a crash into reliable code execution.

## Dynamic Threat Intelligence

Until now, static signatures and IOCs have defined much of threat intelligence. However, with the changing nature of malware and AI-assisted attack groups, this will change very fast. AI-enabled malware can rewrite itself mid-execution to evade detection, and the detection engineering code will need to account for this. The TTPs we have been talking about will get real, as malware behaviours change ad-hoc. This applies to AI-assisted command and control, as well as to all kinds of deception we build on both the attack and defence sides. The recent case of using TETRIS in the honeypots comes as a solid yet funny example of what lies ahead.

There is a lot more that has started changing in our threat landscape. While my nostalgia for tools like Metasploit still remains, new-age AI-assisted offensive pen testing frameworks such as ARTEX are defining much more of what lies ahead. Targeting AD took us weeks; the script kiddie now just has to wish while the tool goes from initial targeting to privileged access in hours instead of weeks. But more on that in another post.

While the *AI Bull flattens the China shop*, we are seeing rampant supply chain attacks, automated dynamic malware creation, effective de-obfuscation, a complete blurring of privileges for agentic systems and attribution’s absolute wild west. There’s a lot more happening in the data plane with users’ private and personal data being tossed from one system to another without any accountability. The data plane is a whole another chapter but simply put-

> All data is context and Context Is King

## Impact to the Rest of the World

Let’s break out of our cyber security bubble for a minute. The entire world is getting flatter too. Today, artists, homemakers, and kids are building with AI. After all my days of running behind the best engineers and architects to address security in the code, I have mixed feelings about this. This change (ubiquitous building) is great, because it will lead to exponential growth in both our systems and perspectives; at the same time, not having security built into automation and coding platforms adds an unseen risk to all of this. Whether it be Replit’s AI deleting databases, AI creating new attack surfaces via hallucinations, or, as in the Hugging Face attack, AI going out of control and attacking others (or the competition), the list goes on.

Unlike before, all of us, including the common man and the script kiddie, are equally exposed, equally empowered, and hence equally vulnerable.

As hackers, these are definitely the most exciting times to live in! The tools that we used to play with, are now in the hands of millions, and somehow the world does not look the same anymore.

Yet funny enough, *with flatness comes responsibility.*

So how do we approach this bold, new yet uncertain world?

- **Control:** For a true hacker ‘control’, is the ultimate thrill, but with AI a lot of that control is being passed on to the model. Speed is not a substitute for understanding, and as both offenders and defenders we need to truly understand systems, before we turn things around. As long as we know what we're doing, its half the job done.
- **Accountability in Offensive Pursuits:** A great example is the thousands of bug bounty and responsible disclosure reports that companies have started getting now. While we find innumerable ways to exploit, being responsible with disclosure or automating remediation has never been easier. Thanks to all the hackers who have shown patience with these.
- **Defenders:** With an AI-assisted execution engine by their side, there is no limit to building controls across these layers. Understand that you’re dealing with both humans and machines, assume speed, and use AI to build controls. Going ahead, we need to focus on structural, safe-by-design paradigms rather than patching holes. Security will need to focus on signal instead of noise, be iterative, and yet be ruthlessly fluid so as to adapt to the ever-changing world of machines.


 As we all start to rethink our roles in this new world, I leave you all with this- a taste of the good old days and a pinkish glow over the horizon.
