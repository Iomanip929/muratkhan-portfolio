# Manual website test results

Date: 2026-12-06
Environment: deployed website, student-reported Safari, Chrome and iPhone.
URL: https://muratkhan-portfolio.freedev.app

| ID | Check | Observed result | Status |
|---|---|---|---|
| MT-01 | English language works | Student reports successful check | PASS |
| MT-02 | Kazakh language works | Student reports successful check | PASS |
| MT-03 | Russian language works | Student reports successful check | PASS |
| MT-04 | Language preference remains after refreshing | Student reports successful check | PASS |
| MT-05 | All navigation buttons work | Student reports successful check | PASS |
| MT-06 | Explore my projects button works | Student reports successful check | PASS |
| MT-07 | GitHub profile link opens correctly | Student reports successful check | PASS |
| MT-08 | All sections display correctly | Student reports successful check | PASS |
| MT-09 | Mobile layout works on iPhone | Student reports successful check | PASS |
| MT-10 | No horizontal scrolling on mobile | Student reports successful check | PASS |
| MT-11 | Keyboard navigation using Tab works | Student reports successful check | PASS |
| MT-12 | Website opens through HTTPS | Student reports successful check | PASS |
| MT-13 | Website works in Chrome and Safari | Student reports successful check | PASS |

Total: 13/13 passed (student-reported). Not independently reproduced by ChatGPT. Detailed viewport, metadata, storage failure, contrast, security and independent tester checks remain open.

Deployment defect: initial hosted HTML appeared unstyled; screenshot showed assets as a file, not a directory. Folder correction alone did not resolve the reported problem. Single-file HTML embedding CSS and JavaScript was supplied and uploaded; subsequent screenshot shows restored styling and Kazakh content. Exact remaining cause was not independently confirmed.
