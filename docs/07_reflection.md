# Reflection (400-600 words)

## From first prompt to launch
I already work as an iOS developer, so most of the engineering in this project was familiar to me: requirements, a small static front end, testing and code review. What made it different was the workflow. I did not write the site line by line; I described the task to an AI assistant (Claude, claude.ai) and then checked, corrected and deployed what it produced.

The first prompt was not a request for code. I uploaded the assignment PDF, the submission guide and the repository template and asked what had to be done. The answer became my backlog. Only after that I gave my real facts: year, major, school, hobbies, subjects, skills, projects, plans, LinkedIn link and a green-and-brown theme. From these facts the first version appeared in one step: a single page with Kazakh, Russian and English texts kept in one file, the required test markers, a mobile menu and an automated test script.

The path from that first version to launch was less smooth than the generation itself. The GitHub connector was not available in my account, so I moved files manually. My first upload to InfinityFree failed because I extracted the archive outside `htdocs`. After the site went online I noticed that the faculty name was wrong. It had come from my own prompt, and the AI had marked it as uncertain but did not change it without my confirmation. After the fix the hosted site still showed the old text because of caching, so a version number was added to the CSS and JS links. Then came a refactoring step and an agentic review.

The new thing for me was the hosting side: creating an InfinityFree account and subdomain, using its file manager and the rule that everything must live in `htdocs`. I had not deployed a site this way before.

## What I verified
I checked every fact on the site myself, because an AI can easily make a profile sound better than it is. My achievements were not ready, so the assistant left them out instead of inventing them. I read all three languages, including the Kazakh text. The automated Playwright tests checked language switching, `<html lang>`, the 375 px layout, links, markers and the absence of secrets. The hosted site could not be tested by the script because InfinityFree blocks bots, so I tested it by hand on my laptop and iPhone, and my sister tested it on an iPhone 15 Pro without remarks. In the review I did not accept suggestions blindly: the focus-outline contrast problem was real and measurable, the `frame-ancestors` idea had to be corrected because browsers ignore it in a meta tag, and the suggestion to add an i18n library was rejected as unnecessary.

## Remaining limitations
- The achievements section is still missing.
- Search engines see only the default Kazakh text, because the other languages are applied by JavaScript.
- InfinityFree's free plan has traffic limits and a bot check, so automated monitoring of the live site is not possible.
- No teacher checkpoint took place, so all checks were self-checks.

## Next improvement
First, add real achievements and short descriptions of the Web Analyzer and Selana projects with screenshots that are safe to publish. Second, move the language versions to separate URLs (`?lang=` or `/ru/`) with server-side text, so every language can be indexed and shared. Third, add security headers through `.htaccess`, if the hosting allows it, to cover clickjacking properly.
