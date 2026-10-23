# Search and AI discovery

Research baseline: 2026-10-02. Reopen the linked official guidance when a changing platform feature or policy affects the run. Adapt checks to the framework and content; this is not a mandate to add every feature.

## Crawl the real site

Build an inventory of intended public pages from routes, content records, navigation, and sitemaps. Compare it with actual production responses and generated HTML where available. Trace links from the home page, including anchors, to find orphan pages and broken destinations. Read existing checks before writing an auditor.

| Area | Evidence and useful action |
| --- | --- |
| Rendering | Confirm meaningful text, links, headings, and metadata in the HTML search engines receive. Prefer existing static rendering or SSR for public content; an interactive client component does not by itself mean the page is invisible. |
| Indexing | Inspect HTTP status, robots meta, bot-specific meta, X-Robots-Tag, robots.txt, and authentication. Correct unintended exclusions on finished public pages. Keep staging, private, empty, and deliberately excluded pages out of indexing. |
| URLs | Align canonical URLs, sitemap entries, internal links, and the intended production host. Inspect HTTP/HTTPS, www/apex, trailing slashes, and redirects for loops or avoidable hops. Fix at the layer issuing the redirect; app code cannot necessarily remove a hosting-level HTTP redirect. |
| Errors | Repair links to missing content. Preserve genuine 404/410 responses for nonexistent or removed content; redirect only to a relevant replacement. Redirecting every missing URL to the home page can create soft 404s. |
| Metadata | Use specific page titles and accurate descriptions, canonical URLs, language, and sharing metadata. Platform limits and search snippets can change; arbitrary character counts are not pass/fail ranking rules. |
| Headings | Give each page an obvious main heading and meaningful section hierarchy. One H1 is a useful site convention, not a special Google ranking requirement. Preserve intentionally valid content structures. |
| Media | Give informative images useful alt text; adjacent redundant/decorative images can use empty alt. Reserve layout space with dimensions or aspect ratio, match responsive sizes to actual layouts, and prioritize genuine above-fold images. Keep suitable vectors and supported social-preview formats; converting every image to WebP is unnecessary. |
| Navigation | Add visible breadcrumbs and matching BreadcrumbList data where a meaningful hierarchy exists. Make important pages reachable through ordinary links, rather than relying on a sitemap alone. |

Sources: [Google developer guidance](https://developers.google.com/search/docs/fundamentals/get-started-developers), [SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing), [HTTP and soft 404s](https://developers.google.com/search/docs/crawling-indexing/http-network-errors), [image guidance](https://developers.google.com/search/docs/appearance/google-images), and [breadcrumbs](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb).

Robots rules affect crawling, not authentication. A crawler-specific group can override wildcard rules, so retain intended path exclusions in every affected group instead of adding a blanket bot allow rule. Google must be able to fetch a page to read its noindex directive. A successful request with a spoofed Googlebot user agent is a diagnostic, not proof that verified Googlebot can pass the CDN or WAF. Use provider inspection reports or authenticated crawler/log evidence where available. Source: [robots group precedence](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec#order-of-precedence-for-user-agents).

## Sitemaps and ownership setup

Use the framework/CMS sitemap mechanism when available. Include intended canonical, indexable, successful pages. Use real content modification dates if known; rebuilding does not mean every page changed. Keep the sitemap publicly accessible and referenced in robots.txt. Preserve existing accurate image/video sitemap entries.

For each requested provider, track these states separately: configuration added locally, deployed, ownership verified, sitemap submitted, and indexing observed.

- **Google Search Console:** Confirm the owner and property. Domain properties cover domain variants and use DNS verification; URL-prefix properties apply to the exact prefix and can use an HTML tag. Use the owner's actual token. In Next.js, native metadata verification renders the tag; check generated homepage HTML, then deployed HTML after an authorized deployment. Keep verification records/tags in place. Submit the real deployed sitemap and inspect important URLs once account access is available.
- **Bing Webmaster Tools:** Verify the correct site using a supported method or import an already verified Google Search Console property. Submit the existing sitemap. Bing also provides reporting for some AI experiences; report only the products and coverage the current UI actually supports.
- **Other engines:** Prioritize by geography and observed audience. DuckDuckGo largely sources traditional results from Bing, so a separate submission campaign is usually unnecessary. Research regional tools only when the target market warrants them.

Sources: [Search Console ownership methods](https://support.google.com/webmasters/answer/9008080), [sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), [Bing setup](https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/), [Bing AI reporting](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/), and [DuckDuckGo sources](https://duckduckgo.com/duckduckgo-help-pages/results/sources).

### IndexNow when updates warrant it

Consider IndexNow for frequently added, changed, or removed public URLs, especially if the CMS/hosting already supports it. Occasional updates can use a simple supported submission without a persistent service.

Follow the [current protocol](https://www.indexnow.org/documentation): host the site's key file at a valid public location; confirm its deployed contents before submission; match host, URL list, and key location; submit actual changed URLs with bounded batches. Notify after publication, not on every page request. Handle invalid keys, mismatched hosts, and rate limits before retrying. A 200 response acknowledges receipt; 202 can mean pending key validation. Neither guarantees indexing. Authorization for one submission does not imply an ongoing scheduled campaign.

## Structured data and trustworthy content

Use accurate schema for visible content: Organization/WebSite, Service, CreativeWork, Article, BreadcrumbList, or applicable product/local/video types. Connect stable entity IDs and preserve existing relationships. Validate syntax and provider eligibility. Schema alone cannot make a business eligible for a feature.

Use genuine author information where authorship helps readers assess an article. A service or portfolio page need not invent a person, biography, credentials, address, reviews, customer results, or awards to satisfy a generic checklist.

As of this research, Google retired FAQ rich results on May 7, 2026. Read the [current updates](https://developers.google.com/search/updates) before treating FAQ markup as an SEO feature. Add useful visible FAQs when customers need them, rather than manufacturing questions for schema.

AI-assisted writing is judged through content quality and spam policies, rather than a blanket ban. Ground facts, descriptions, alt text, and schema in real evidence. Avoid scaled pages whose only purpose is targeting query variants. Sources: [structured data rules](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), [generative content guidance](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content), and [spam policies](https://developers.google.com/search/docs/essentials/spam-policies).

## AI search access

Research crawler policies for the target products. Search indexing, user-triggered retrieval, and model training are different purposes. Preserve each site's chosen training exclusions while diagnosing search access.

| Provider | Search crawler at research date | Official reference |
| --- | --- | --- |
| OpenAI | OAI-SearchBot; GPTBot is a separate training control | [Crawler documentation](https://developers.openai.com/api/docs/bots) |
| Anthropic | Claude-SearchBot; Claude-User handles user requests, ClaudeBot can collect training content | [Crawler policy](https://privacy.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| Perplexity | PerplexityBot; user-directed retrieval has a separate agent | [Crawler documentation](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) |

Check production robots rules and provider-specific groups, resource access, and CDN/WAF challenges. Narrow any authorized WAF exception using the provider's documented verification method or current IP ranges, rather than trusting a user-agent name alone. Access permits discovery, not guaranteed citations.

Google says its AI search features use normal SEO foundations and do not require llms.txt or special AI markup. Preserve an existing useful llms.txt for other documented consumers, but do not create one as a guaranteed visibility tactic. Favor original evidence, clear explanations, crawlable pages, and consistent business identity. Source: [Google's AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

## Performance evidence

Use available real-user data first. Measure bottlenecks before changing code. For comparisons, keep page, viewport, pixel density, network, cache state, motion preference, and workload consistent; disclose important limits. HTTP response time and transferred bytes are useful diagnostics but are not complete page-load, LCP, INP, or CLS measurements.

The [Web Vitals guidance](https://web.dev/articles/vitals) currently identifies good field thresholds as LCP at most 2.5s, INP at most 200ms, and CLS at most 0.1, assessed at the 75th percentile with mobile and desktop segmentation. Check current definitions before using them. An arbitrary “loads under 2s” claim cannot replace these measurements.

When browser testing has not been requested, inspect HTTP, generated HTML, asset dimensions/sizes, font behavior, reserved embed space, and existing telemetry. Label missing field or browser measurements as unmeasured. An optimization to reduced-motion fallback images should not be presented as a reduction in every visitor's video downloads.
