---
layout: default
title: AOP Proceedings
description: Conference proceedings series, volume archive and information for conference organizers.
---
<div class="hero" markdown="1">
<small>CONFERENCE PROCEEDINGS SERIES</small>
# AOP Proceedings
A scholarly publication series for research presented at academic conferences.

[Browse volumes](#volume-archive){: .action} · [For conference organizers](for-organizers/)
</div>

<div class="publication-meta" markdown="1">
**Publisher:** American Observer Press  
**Publication Format:** Online  
**Language:** English  
**Online ISSN:** Application pending  
**Frequency:** Irregular  
**Access model:** Open access (planned)  
**First volume:** Planned for 2027
</div>

## Publishing framework

AOP welcomes conference proceedings proposals in engineering and technology, AI and digital innovation, business and economics, and education and social sciences.

<figure style="margin: 1.25rem 0 2rem;">
  <img src="{{ '/assets/proceedings-framework.webp' | relative_url }}" alt="AOP conference proceedings publishing framework: subject areas, proposed publishing services and editorial workflow" width="1536" height="1024" style="display:block;max-width:100%;height:auto;" loading="lazy" decoding="async">
  <figcaption>Conference proceedings publishing framework. Services are subject to publishing agreement and eligibility.</figcaption>
</figure>

## Volume archive
{: #volume-archive}

{% assign volumes = site.volumes | sort: 'volume' | reverse %}
{% for v in volumes %}
<div class="archive-entry">
<small>Volume {{ v.volume }} · {{ v.date | date: '%Y' }}</small>
<h2><a href="{{ v.url | relative_url }}">{{ v.title | escape }}</a></h2>
<p>{{ v.conference | escape }}</p>
{% if v.editors %}<p>Editors: {{ v.editors | join: ', ' | escape }}</p>{% endif %}
</div>
{% else %}
No volumes have been published yet.
{% endfor %}

## Publishing with AOP

Conference organizers may propose a proceedings volume. Proposals should identify the organizing institution, conference scope, editorial committee, peer-review process and anticipated publication schedule. Publication is subject to editorial assessment and agreement.

[Information for organizers](for-organizers/) · [Publishing policies]({{ '/policies/' | relative_url }}) · [Contact the publisher]({{ '/about/' | relative_url }}#contact)

## Discoverability and preservation

Published papers are intended to have individual landing pages, bibliographic metadata, downloadable full text and citation information. DOI links will be displayed only after registration. Inclusion in external indexing or preservation services is not guaranteed.

<section aria-label="Interested in Proceedings Publishing with AOP?" style="margin:2rem 0;padding:clamp(1rem,4vw,2rem);text-align:center;background:#faf6f7;border:1px solid #e4d6dc;border-radius:8px;overflow-wrap:anywhere;">
  <h2 style="color:#800040;margin:0 0 .75rem;">Interested in Proceedings Publishing with AOP?</h2>
  <p style="margin:0 auto 1.25rem;max-width:680px;">Contact <a href="mailto:info@americanobserver.press">info@americanobserver.press</a> for conference proceedings publishing proposals, submission requirements, and further information.</p>
  <a href="mailto:info@americanobserver.press" style="display:inline-block;background:#800040;color:#fff;padding:.75rem 1.25rem;border-radius:5px;font-weight:600;text-decoration:none;">Contact the Publisher</a>
</section>
