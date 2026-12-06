# Design baseline (draft)

Architecture: static HTML + CSS + JavaScript. A single page uses semantic sections and anchor navigation. Translation strings live in a dedicated JS module/file. The language controller updates text, title, description and document lang, preserves the section, and stores only the selected language with a safe fallback. No backend, database, analytics or login. Use a public professional contact link instead of a form. Hosting serves static files over HTTPS.

Sitemap: Home → Education → Learning → Projects → Activities → Future plans → Contact/Privacy. Every section is reachable from navigation and the language selector is globally accessible.

Desktop wireframe (low fidelity):
```text
+----------------------------------------------------------+
| Portfolio       Home Education Projects ...   KK RU EN   |
+----------------------------------------------------------+
| Intro / headline                        Short summary    |
| [View projects]                                          |
+----------------------------------------------------------+
| Education / Learning       | Projects / verified links   |
+----------------------------------------------------------+
| Activities / interests     | Future plans               |
+----------------------------------------------------------+
| Contact / privacy notice                                 |
+----------------------------------------------------------+
```
Mobile wireframe:
```text
+-------------------------+
| Portfolio     KK RU EN |
| Section navigation     |
+-------------------------+
| Intro                  |
| [View projects]        |
| Education              |
| Learning               |
| Projects               |
| Activities             |
| Future plans           |
| Contact / privacy      |
+-------------------------+
```

ADR-01: Static architecture rather than React or PHP. Advantages: straightforward InfinityFree deployment, small bundle, no runtime dependencies. Trade-off: no server-side services or dynamic administration.
ADR-02: Client-side locale dictionaries rather than duplicating pages. Advantages: consistent structure, preserved section and easier maintenance. Trade-off: JS is needed for switching; default English HTML must remain usable without JS.
ADR-03: Professional link instead of contact form. Advantages: no personal data collection, validation or server-side storage. Trade-off: visitors leave the site for contact. Document forms as not applicable, not a passed test.

Reusable assets: default system fonts, native HTML/CSS/JS only. Record any third-party component actually introduced, its license and source. Diagrams are in ../diagrams.
