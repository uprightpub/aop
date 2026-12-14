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
**Online ISSN:** Application pending  
**Frequency:** Irregular  
**Access model:** Open access (planned)  
**First volume:** Planned for 2027
</div>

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

[Information for organizers](for-organizers/) · [Publishing policies]({{ '/policies/' | relative_url }}) · [Contact the publisher]({{ '/contact/' | relative_url }})

## Discoverability and preservation

Published papers are intended to have individual landing pages, bibliographic metadata, downloadable full text and citation information. DOI links will be displayed only after registration. Inclusion in external indexing or preservation services is not guaranteed.
