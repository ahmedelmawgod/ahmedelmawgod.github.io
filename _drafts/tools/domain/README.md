# Moving the site to ahmedelmawgod.com

**DONE on 25 Dec 2026 (PR #40 by another session, PR #41 for the sitemap files, CV PDFs and share images).** Kept as a record; do not run it again and never merge `claude/domain-move`.

Ahmed chose the name on 25 Dec 2026. The domain is not bought yet, and nobody has checked that it is free.
Branch `claude/domain-move` holds a finished copy of main (dc3694f) with the new address. **Do not merge it before the DNS works:**
the CNAME file makes GitHub send every visitor to the new domain at once.

## DNS (source: GitHub docs, "Managing a custom domain", read 25 Dec 2026)
| Type | Name | Value |
|---|---|---|
| A | @ | 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 (four records) |
| AAAA | @ | 2606:50c0:8000::153, 2606:50c0:8001::153, 2606:50c0:8002::153, 2606:50c0:8003::153 (four records) |
| CNAME | www | ahmedelmawgod.github.io |
| TXT | _github-pages-challenge-ahmedelmawgod | the code from github.com/settings/pages › Add a domain (only Ahmed can see it) |
Delete the registrar's parking A records and any forwarding. On Cloudflare set the records to "DNS only" until the certificate is issued.
If a CAA record exists, one must allow letsencrypt.org. No wildcard (*) record.

## Day of the switch
1. Ahmed: domain bought, domain verified in his GitHub profile (TXT), DNS records in place. Check them before going on.
2. Pause publishing for the day. Pull main. Tell Instinct in the shared sheet that the sitemap files change in this PR.
3. Branch from main, then `move_domain.py <repo> --sitemap`, `cards.py <repo>`, `cv.py <repo>`. The branch above is only a rehearsal if main has moved on.
4. Run audit.py with the new BASE: the result must match main's. PR, merge.
5. On the drafts branch: `move_domain.py --drafts .`, commit, push. Old Google Docs keep the old address in their data table; the site is not affected.
6. Check: https://ahmedelmawgod.com opens, www goes to it, and an old address (e.g. /ar/articles/robots-txt/ on github.io) answers with a 301 to the same page.
   GitHub does this redirect by itself for a user site; its docs do not spell it out, so test it.
7. Ahmed: repository Settings › Pages › tick "Enforce HTTPS" once the certificate is ready (minutes to an hour, up to 24 h).
8. Search Console: add the new domain, submit the sitemap, then Settings › Change of address from the old property. Same for Bing.
9. Change the link on LinkedIn, Google Business Profile and any directory. The dashboard at /admin/ asks for the token again, because the browser saves it per address.
10. Never let the domain expire, and never delete the CNAME file.
