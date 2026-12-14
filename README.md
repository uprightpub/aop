# American Observer Press — publication administration

Internal repository instructions (README is excluded from the public Jekyll site).

## Publish a proceedings volume

1. Obtain editorial approval, signed publishing terms, final PDFs and verified metadata.
2. Upload the volume PDF to assets/pdfs/ and create a Markdown file under _volumes/ using the example below.
3. Upload each paper PDF and create its metadata file under _papers/.
4. Use the same numeric volume value on the volume and all its papers. Use unique article numbers. Set stable permalinks and use the actual volume permalink in volume_url.
5. Commit and check the Pages deployment, volume archive, table of contents, PDF links, citation metadata, search and sitemap.

Illustrative front matter only; do not publish placeholders.

```yaml
---
layout: volume
title: "Actual volume title"
volume: 1
date: YYYY-MM-DD
conference: "Actual conference name"
conference_dates: "Actual dates"
venue: "Actual venue"
editors:
  - "Actual editor name"
permalink: /proceedings/volume-1/
pdf: /assets/pdfs/volume-1.pdf
---
```

```yaml
---
layout: article
title: "Actual paper title"
date: YYYY-MM-DD
volume: 1
volume_url: /proceedings/volume-1/
article_number: 1
conference: "Actual conference name"
authors:
  - name: "Actual author name"
    affiliation: "Actual affiliation"
abstract: "Approved abstract"
keywords: ["keyword one", "keyword two"]
permalink: /proceedings/volume-1/article-1/
pdf: /assets/pdfs/article-1.pdf
apa_citation: "Verified APA 7 citation"
---
```

Optional fields: doi (registered DOI only), issn (assigned ISSN only), pages, license, license_url, and author orcid (identifier without URL). Omit unknown fields. Add references and other approved text below the front matter. Never publish a placeholder DOI, identifier, date or author.

Books and chapters use _books/ and _chapters/ collections; chapters can use the article layout. Book catalogue entries require a title and stable permalink.

## Pre-migration checks

- Verify Pages build success and all public navigation links.
- Test desktop and mobile layout, manuscript submission, mail and phone links.
- Check search.json, search results, sitemap.xml, canonical URLs and structured data.
- Test actual volume and article records, PDFs, BibTeX and RIS when approved content exists.
- Confirm external profile URLs and journal sites.
- At migration only: configure custom domain and DNS, update url and baseurl in _config.yml, enable HTTPS, verify root robots.txt and sitemap, then configure search engine webmaster tools.
