---
layout: default
title: Books & Chapters
description: Scholarly books, edited volumes, book chapters and publishing proposals at American Observer Press.
---
<div class="hero" markdown="1">
<small>SCHOLARLY BOOK PUBLISHING</small>

# Books & Chapters

American Observer Press welcomes proposals for scholarly books and edited collections across academic disciplines.

[Browse catalogue](#book-catalogue){: .action} · [Contact the publisher]({{ '/about/' | relative_url }}#contact)
</div>

<div class="publication-meta" markdown="1">
**Publisher:** American Observer Press  
**Proposed publication format:** Online  
**Proposed language:** English
</div>

## Publication types

- **Research monographs:** Book-length scholarly studies.
- **Edited volumes:** Collections of contributions organized around a coherent academic theme.
- **Book chapters:** Individual scholarly contributions within edited volumes.

## Books & chapters catalogue
{: #book-catalogue}

{% for b in site.books %}
- [{{ b.title | escape }}]({{ b.url | relative_url }})
{% else %}
No books are currently listed in this catalogue.
{% endfor %}

## Publishing proposals

Authors and volume editors may submit a publishing inquiry outlining the proposed title, scope, intended readership, author or editor details, chapter outline and anticipated manuscript completion date.

Proposals are subject to editorial assessment and a publishing agreement. ISBN and DOI registration may be arranged where applicable and subject to eligibility; identifiers will be displayed only after assignment or registration.

[Publishing policies]({{ '/policies/' | relative_url }}) · [Submit a publishing inquiry]({{ '/about/' | relative_url }}#contact)
