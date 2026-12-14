---
layout: default
title: AOP Proceedings
description: Conference proceedings series, volume archive and information for conference organizers.
---
<div class="hero aop-proc-hero">
  <div class="aop-proc-intro">
    <small>CONFERENCE PROCEEDINGS SERIES</small>
    <h1>AOP Proceedings</h1>
    <p>A scholarly publication series for research presented at academic conferences.</p>
    <p><a class="action" href="#volume-archive">Browse volumes</a> · <a href="{{ '/proceedings/for-organizers/' | relative_url }}">For conference organizers</a></p>
  </div>
  <dl class="aop-proc-meta">
  <div><dt>Publisher</dt><dd>American Observer Press</dd></div>
  <div><dt>Publication format</dt><dd>Online</dd></div>
  <div><dt>Language</dt><dd>English</dd></div>
  <div><dt>Online ISSN</dt><dd>Application pending</dd></div>
  <div><dt>Frequency</dt><dd>Irregular</dd></div>
  <div><dt>Access model</dt><dd>Open access (planned)</dd></div>
  <div><dt>First volume</dt><dd>Planned for 2027</dd></div>
</dl>
</div>

<style>
.hero.aop-proc-hero {display:grid;grid-template-columns:minmax(0,1.85fr) minmax(0,1fr);gap:clamp(1rem,3vw,2.5rem);align-items:center;padding:clamp(1.25rem,4vw,3rem)}
.aop-proc-intro {min-width:0}
.aop-proc-intro p:last-child {margin-bottom:0}
.aop-proc-meta {margin:0;padding:0;line-height:1.55;font-size:.95rem}
.aop-proc-meta div {margin:.12rem 0;overflow-wrap:anywhere}
.aop-proc-meta dt,.aop-proc-meta dd {display:inline;margin:0}
.aop-proc-meta dt {font-weight:700}
.aop-proc-meta dt::after {content:": "}
.aop-proc-meta dd {font-weight:400}
.aop-proc-framework {display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.35fr);gap:1.5rem;align-items:center;margin:0 0 1.25rem}
.aop-proc-framework figure {margin:0 auto;max-width:680px;width:100%}
.aop-proc-framework img {display:block;width:100%;height:auto}
.aop-proc-framework figcaption {font-size:.8rem;line-height:1.4;margin-top:.4rem;color:#62565c}
.aop-proc-framework ul {padding-left:1.2rem;margin:.5rem 0}
.aop-proc-framework li {margin:.25rem 0}
@media(max-width:700px){.aop-proc-framework {grid-template-columns:1fr;gap:.75rem}}
@media(max-width:800px){.hero.aop-proc-hero {grid-template-columns:1fr;gap:1rem}.aop-proc-meta {border-top:1px solid #d6dce1;padding-top:1rem}}
.aop-proc-section {margin:40px 0}
.aop-proc-framework-section > h2 {margin-top:0}
.aop-proc-framework-section > h2::after {content:"";display:block;width:48px;height:3px;background:#800040;margin-top:.65rem}
.aop-proc-details {background:#f4f6f8;border-radius:8px;padding:clamp(1rem,3vw,1.875rem)}
.aop-proc-details h2 {margin-top:0}
.aop-proc-details > section + section {border-top:1px solid #d6dce1;margin-top:1.5rem;padding-top:1.5rem}
.aop-proc-empty {background:#fff;border:1px solid #d6dce1;border-radius:6px;padding:1rem;margin:0}
.aop-proc-details p:last-child {margin-bottom:0}
@media(max-width:700px){.aop-proc-section {margin:24px 0}.aop-proc-details > section + section {margin-top:1rem;padding-top:1rem}}
</style>

<section class="aop-proc-section aop-proc-framework-section" aria-labelledby="publishing-framework">
<h2 id="publishing-framework">Publishing framework</h2>

<div class="aop-proc-framework">
  <div>
    <p>AOP welcomes conference proceedings proposals in the following subject areas:</p>
    <ul>
      <li>Engineering and technology</li>
      <li>AI and digital innovation</li>
      <li>Business and economics</li>
      <li>Education and social sciences</li>
    </ul>
  </div>
  <figure>
    <img src="{{ '/assets/proceedings-framework.webp' | relative_url }}" alt="AOP conference proceedings publishing framework: subject areas, proposed publishing services and editorial workflow" width="1536" height="1024" loading="lazy" decoding="async">
    <figcaption>Services are subject to publishing agreement and eligibility.</figcaption>
  </figure>
</div>

</section>

<div class="aop-proc-section aop-proc-details">
<section aria-labelledby="volume-archive">
<h2 id="volume-archive">Volume archive</h2>

{% assign volumes = site.volumes | sort: 'volume' | reverse %}
{% for v in volumes %}
<div class="archive-entry">
<small>Volume {{ v.volume }} · {{ v.date | date: '%Y' }}</small>
<h2><a href="{{ v.url | relative_url }}">{{ v.title | escape }}</a></h2>
<p>{{ v.conference | escape }}</p>
{% if v.editors %}<p>Editors: {{ v.editors | join: ', ' | escape }}</p>{% endif %}
</div>
{% else %}
<p class="aop-proc-empty">No volumes have been published yet.</p>
{% endfor %}

</section>
<section aria-labelledby="publishing-with-aop">
<h2 id="publishing-with-aop">Publishing with AOP</h2>

<p>Conference organizers may propose a proceedings volume. Proposals should identify the organizing institution, conference scope, editorial committee, peer-review process and anticipated publication schedule. Publication is subject to editorial assessment and agreement.</p>

<p><a href="{{ '/proceedings/for-organizers/' | relative_url }}">Information for organizers</a> · <a href="{{ '/policies/' | relative_url }}">Publishing policies</a></p>

</section>
<section aria-labelledby="discoverability-and-preservation">
<h2 id="discoverability-and-preservation">Discoverability and preservation</h2>

<p>Published papers are intended to have individual landing pages, bibliographic metadata, downloadable full text and citation information. DOI links will be displayed only after registration. Inclusion in external indexing or preservation services is not guaranteed.</p>
</section>
</div>

<section class="aop-proc-section" aria-label="Interested in Proceedings Publishing with AOP?" style="padding:clamp(1rem,3vw,1.5rem);text-align:center;background:#faf6f7;border:1px solid #e4d6dc;border-radius:8px;overflow-wrap:anywhere;">
  <h2 style="color:#800040;margin:0 0 .75rem;">Interested in Proceedings Publishing with AOP?</h2>
  <p style="margin:0 auto 1.25rem;max-width:680px;">Contact <a href="mailto:info@americanobserver.press">info@americanobserver.press</a> for conference proceedings publishing proposals, submission requirements, and further information.</p>
  <a href="mailto:info@americanobserver.press" style="display:inline-block;background:#800040;color:#fff;padding:.75rem 1.25rem;border-radius:5px;font-weight:600;text-decoration:none;">Contact the Publisher</a>
</section>
