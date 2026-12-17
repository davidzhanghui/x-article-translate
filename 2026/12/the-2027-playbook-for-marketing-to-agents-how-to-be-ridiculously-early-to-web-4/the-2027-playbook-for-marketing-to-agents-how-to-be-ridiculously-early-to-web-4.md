# The 2027 Playbook for Marketing to Agents: How to be ridiculously early to Web 4.0

- **Author:** Rob Hoffman (@RobHoffman_)
- **Published:** 2026-12-16T19:59:06.000Z
- **Source:** https://x.com/RobHoffman_/status/2133290842538279117

![Cover](./images/cover.jpg)

---
Agent-first websites are the biggest growth arbitrage in tech.

Bots and agents now make up more of the internet's traffic than humans. But research shows 97% of sites are not agent-ready.

In this article you’ll learn how to make your site agent-optimized, then write specific words, in the right order, to make agents buy from you.

This is the full system we use to help get companies like beehiiv, ClickFunnels, and Automattic recommended by agents.

Behind the scenes I’ve also been working with Peec AI, one of the biggest AI Visibility tools in the world.

Our goal was to combine their research, analyzing 100M+ AI chats and 80M+ web pages every month, with what we’ve learned from launching Agent-Led-Growth programs for some of the fastest growing tech companies in the world.

For the first time, I’m sharing everything we’ve learned.

Here is the full playbook.

## 1. Allow agents to access your website

Most sites were built for the human-web.

Humans see pages with colours, pictures, buttons, and neatly organized paragraphs.

But agents don’t have eyes; they digest code.

Most websites use outdated code, which isn't optimized for agents. [Use this free tool to check whether agents can actually read your website](https://peec.ai/is-my-site-agent-ready?utm_source=contact&utm_medium=partner&utm_campaign=is-my-site-agent-ready).

Here's an example of how an agent reads a website differently than a human.

Here’s why most sites fail this check:

If your pages use static images, or components like buttons and form fields that only become visible to humans when rendered by JavaScript, agents probably can’t see them.

Some of this will sound complicated. But here’s the gist:

Your page is powered by HTML. Some HTML is written in plain language, but in many cases, it may contain little pieces of code like “script tags” and “div blocks.”

They look like this:

![Figure 1](./images/figure-01.jpg)

This code is designed to load a human-readable version of the page when somebody opens that page on their browser. This works because a programming language called JavaScript will turn these little pieces of code into things like images or widgets on the page that a human sees in their browser.

The problem is: agents don't open pages in a browser. So this information is invisible to them.

The solution is to make your site readable by agents.

There are many things you can do to make it easy for agents to read your site. This is important because if agents can't read you, they can't recommend you.

Here are the 3 biggest technical fixes you should implement today:

**1. Optimize your “accessibility tree” for agents**

You’ve probably never heard of an accessibility tree. But virtually every page on the internet has one.

It’s a stripped-down, plain-language version of your page that helps “screen reader” software understand and explain non-text page components, like images and buttons, to vision-impaired users.

How to view your accessibility tree in your browser.

It’s also what agents use to read and interact with your content.

And if you don’t properly label things like buttons, menus, and form fields, agents can’t see them, and therefore, cannot properly navigate your page.

**Do these 4 things to optimize your accessibility tree for agents:**

1. **Add names to all icon buttons.** For example, label your three line hamburger menu: aria-label="Open menu"
2. **Add a <label> tag with a name to every form field.** Name examples: "phone," "first name," or "email"
3. **Add descriptive alt text to your images.** Imagine you're explaining the image to a blind person. Example: "overhead view of a white horse running"
4. **Avoid putting important context in images.** Everything must be machine readable.

**2. Render your site "server side"**

As we talked about above, most sites use things like script tags and div blocks that are rendered by JavaScript once someone opens the page on their browser. This is called “client side” rendering.

The problem is, most AI crawlers don’t open pages in browsers or run JavaScript. They only understand the “server side” version of your page.

This is why you need to build your pages with “raw HTML” for the agentic web.

Here’s what it looks like:

**GOOD =**

```
<p>Pro plan: $49 per month</p>
```

**BAD =**

```
<div id="price"></div>
<script>loadPrice()</script>
```

In both examples a human user would see "$49 per month" on the page. But agents would only see this in the first example, whereas the second example would show up blank.

It’s especially important to have your pricing, proof, and product specs in raw HTML. Agents use this information to understand your company and products, and decide whether you’re a trustworthy source.

Remember: if agents can’t read it, they can’t recommend it.

**3. Update your robots.txt to let agents in**

Your robots.txt file is like the bouncer for your website. When bots show up to your site, if they’re not “on the list,” they can’t enter.

You can normally find your robots.txt file by typing [yourdomain].com/robots.txt into your browser.

If you haven’t manually updated your robots.txt file it's possible your website is still using an old template that blocks most AI agents from accessing your site.

In the Web 4.0 era, it won’t matter how good your content is if agents can’t read and retrieve it.

Answer engines deploy several types of bots to crawl your site. They typically serve three main purposes: training, indexing, and retrieving.

**Here’s how they work:**

**Indexing bots** collect and organize the internet’s information to make it easy to later find and retrieve answers to users’ searches.

**Training bots** are constantly searching for and storing new, useful information that will make AI models smarter, like feeding knowledge into a massive silicon-based super brain.

**Retrieval bots** are deployed by answer engines like ChatGPT every time you ask a question that can’t be easily answered by the model’s training data. They are responsible for finding and citing your content, which often results in your products getting recommended to humans, or directing traffic to your website.

For the most part, you should let all indexing and retrieval bots access your site (if your goal is more AI Visibility, rankings, and recommendations). But training bots are a bit more nuanced.

On one hand, blocking them prevents the big AI Labs from commoditizing your content. On the other, it means Answer Engines will be less likely to recommend you if users ask questions where the answer comes from training data (versus a live retrieval of web content).

At the very least, it’s usually a good idea to rate-limit training bots. This is because too many training bots can slow down your website. But that’s a job for your CDN or firewall, like Cloudflare, not your Robots.txt documentation.

To get the full picture, let me start by giving you a breakdown of all the major bots and what they do.

Then I’ll give you a simple checklist for which bots to allow onto your site.

And finally, a Robots.txt file you can copy and paste.

**These are the bots currently being used by the big AI Labs and personal agent companies:**

**OpenAI:**

1. GPTBot: OpenAI’s training bot.
2. OAI-SearchBot: The retrieval bot that is responsible for citations and traffic from ChatGPT.
3. ChatGPT-User: This bot is only used when a human asks ChatGPT to read or take actions on specific pages. This bot doesn’t affect your search visibility. (It also generally bypasses robots.txt rules).

**Google:**

1. Googlebot: This is Google's indexing bot. It builds the Google Search index and Google's AI Overviews.
2. Google-Extended: This isn’t so much a bot as a setting in your robots.txt file. You can use it to control whether the pages Googlebot crawled can be used to train future Gemini models.
3. Google-Agent: only used when a human asks one of Google’s agents to visit or take actions on specific pages. Like ChatGPT-User bot, it also bypasses robots.txt instructions.

**Anthropic:**

1. ClaudeBot: Anthropic's training bot.
2. Claude-SearchBot: Anthropic's indexing bot. Make sure you allow this bot to access your site. Blocking it stops Claude from indexing your content for search, which, as a result will prevent Claude from citing your pages in its answers.
3. Claude-User: The retrieval bot that is responsible for citations and traffic from Claude.
4. Claude-Agent: the bot that executes Claude’s “browser use” feature.

**Perplexity:**

1. PerplexityBot: Perplexity's indexing bot. Allow this bot to access your site.
2. Perplexity-User: used when humans ask Perplexity to visit or take actions on specific pages. Like ChatGPT-User and Google-Agent bots, it also bypasses robots.txt instructions.

**Meta Muse:**

1. meta-externalagent: Meta's training bot. Also used to index content for Meta’s products, so worth allowing access to your site.
2. meta-webindexer: Meta's indexing bot. Allow this bot to access your site!
3. meta-externalfetcher: helps humans execute specific tasks on requested pages. Similar to ChatGPT-User, Perplexity-User, and Google-Agent bots, it also bypasses robots.txt instructions.

![Figure 2](./images/figure-02.jpg)

**This is the most optimized Robots.txt file for most websites (copy and paste this):**

```
# robots.txt template - optimized for Google + AI search visibility
# Replace example.com with your domain, then edit the "junk paths" for your site.
#
# How groups work: a bot follows ONLY the most specific group that names it,
# and ignores the "*" group. That's why every bot is listed in ONE shared group
# below, so they all get the same junk-path rules.
# ------------------------------------------------------------
# Search, AI search, retrieval and agent bots: ALLOW
# ------------------------------------------------------------
User-agent: Googlebot
User-agent: Google-Extended
User-agent: Bingbot
User-agent: Applebot
User-agent: Applebot-Extended
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: GPTBot
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: ClaudeBot
User-agent: PerplexityBot
User-agent: Perplexity-User
User-agent: meta-webindexer
User-agent: meta-externalagent
User-agent: meta-externalfetcher
User-agent: *


# --- Junk paths: edit to match your site ---
# Internal search results
# (trailing / and ? matter: "Disallow: /search" alone would also block
#  pages like /search-engine-optimization-guide)
Disallow: /search/
Disallow: /search?
Disallow: /*?s=
Disallow: /*?q=
Disallow: /*&q=


# Faceted navigation / filters / sorting
Disallow: /*?*sort=
Disallow: /*?*filter=
Disallow: /*?*orderby=


# Thin tag archives (remove if your tag pages get traffic)
Disallow: /tag/


# Private / transactional pages
Disallow: /cart/
Disallow: /checkout/
Disallow: /account/
Disallow: /login/


# WordPress admin (keep admin-ajax open)
Disallow: /wp-admin/
Allow: /wp-admin/admin-ajax.php


# Never block CSS or JS - Google needs them to render pages
Allow: /*.css$
Allow: /*.js$


# ------------------------------------------------------------
# OPTIONAL: block AI training only (doesn't affect citations)
# To use: delete GPTBot and ClaudeBot from the group above,
# then uncomment the lines below.
# Keep Google-Extended and meta-externalagent allowed:
# blocking them can cost you Gemini and Meta AI visibility.
# ------------------------------------------------------------
# User-agent: GPTBot
# User-agent: ClaudeBot
# Disallow: /


# ------------------------------------------------------------
# Sitemaps: use full URLs; list each one
# ------------------------------------------------------------
Sitemap: https://example.com/sitemap.xml
```

**This is what an optimized Robots.txt looks like on a live site:**

An example of an optimized robot.txt file for agentic search.

## 2. Build the following ~30 pages

Humans hate choice.

Long menus overwhelm us. We don't even like choosing the restaurant ("what do you want for dinner?").

So people will hand more and more of those decisions to their agents. And agents make recommendations largely based on bottom-of-funnel pages that accurately compare products on the market.

These are pages that typically have “best,” “vs,” or “alternatives” in the titles.

Most companies would benefit from putting their heads down, and not picking them back up until the following pages are created:

![Figure 3](./images/figure-03.jpg)

- **Best [product]:** create a page like this for each core feature, product or service you offer. These are some of the most important pages you can build to attract net-new customers.
- **[Competitor] vs [competitor] vs [your brand]:** make these comparison pages for each of your major competitors. Start with the comparisons your customers are most likely to create (i.e. HubSpot vs Salesforce). These pages will help introduce you to people who have heard about your competitors, but haven’t yet heard about your brand.
- **[Competitor] vs [your brand]:** Create a comparison page for each of your main competitors. Since somebody searching this keyword will already know about your brand, the job of this page is more to train answer engines and agents to describe your company accurately, and sell your value props, to customers looking to make a buying decision.
- **[Competitor] alternatives:** Create an alternatives page for each of your main competitors. Buyers searching this already want to switch, which makes these some of your highest-converting pages. List 5 to 8 real options, include transparent pricing and proof, and spell out who each alternative fits best.
- **[Product] for [ICP]:** Long-tail product pages are one of the most slept-on strategies in AI search. Product pages represent something like 25% of all citations for bottom-of-funnel searches. And more and more, agents will draw upon the personalised information they have about their user. In the past, most companies had a handful of broad product pages on their site. In the future, you’ll need to build long-tail product pages for each ideal customer profile you sell to (example: "CRM for ad agencies"). Just make sure these pages are unique and include “information-gain” assets that prove your specialization. (We'll talk more about information-gain assets in section 5.)
- **[Product] for [use case]:** Basically the same concept as the bullet point above, but for use cases instead of customer profiles. Create one page for each core use case or problem your product solves.
- **[Product] for [industry]:** Same concept as the two bullet points above, but for every industry you serve. Just remember to add industry-specific proof and information-gain assets. Also, you don't necessarily need long-tail product pages for each of these three categories (ICP, use cases, and industry.) Just choose the ones that are most honest. Without proof, you risk thin content or spam penalties. So make sure you have things like case studies and testimonials dialled in on these pages.
- **[Competitor] reviews:** Publish honest reviews of each competitor your customers are searching for. Try to keep the facts straight. Don’t say things like “this project management tool is confusing and lame.” Major turn-off for agents. But covering facts like competitor pricing, features, use cases, and even customer feedback quoted from 3rd party review sites are all objective facts. Write this content like a review on Wirecutter. Then interlink this content with your other comparison pages.

**Here’s how to create these pages correctly:**

How to properly create 'comparison' pages to attract agents.

Remember: there's no specific number of pages you need to create. It’s not a science. Your goal is to own the narrative for any bottom-of-funnel searches your customers make. Therefore, the number of pages you make should be based on the searches your customers are making, and what unique and useful information you can add to the conversation.

Use Ahrefs or Semrush to see which competitors your buyers actually search when comparing products in your niche. These are the most important competitors to publish comparison pages about.

Make sure each page is 80%+ original information. You may be tempted to use the same copy across similar page types, but if all your comparison pages sound too similar, they may get marked for thin content or spam. And it isn’t just about re-writing sentences.

I also mentioned “information gain” a few times in this section. Really, I just mean useful information that doesn't exist elsewhere on the internet. This is one of the most important concepts to keep in mind when creating content for the agentic web.

I'll cover it at length in section 5.

## 3. Create clear documentation for agents

Agent-led growth means getting agents to recommend your product, then set it up for the user, almost autonomously.

For example, if you ask Meta Muse what newsletter platform to use, it will recommend our client, beehiiv, then offer to get you set up on the platform. Aside from the initial question, all the user has to do is respond "yes" to their agent. It’s the most frictionless customer acquisition channel on earth.

But you need the right product and API documentation to make this possible.

There are other types of documentation that you've probably heard about, like LLMs.txt, which are debatable in terms of their impact on agentic marketing.

Most research has found that LLMs.txt does not impact citations. One Ahrefs study of 137,000 sites found that 97% of llms.txt files got zero traffic (human or bots) over the course of a month.

But it's interesting to know that nearly all the big AI labs, like Anthropic and OpenAI, have an LLMs.txt file. So do companies like Stripe, Vercel, and Cloudflare. In theory, marketing to agents is all about factual efficiency. So it can’t hurt to have your key product information in one place with zero marketing fluff.

In the end, llms.txt is an easy document to put together with very little downside. And there are interesting use cases for this document besides just AI citations.

**Take a look at Stripe's documentation:**

An example of what the gold standard for agent optimized documentation looks like.

One use case we've been experimenting with is using llms.txt as a central source of truth: all your key product information, organized in a Markdown file that AI can easily pull from. Then, building an AI workflow to periodically fact check and programmatically update your other pages (like the ones we spoke about in the last section) against this file.

(Skip to section 7 to see exactly how this system works)

We started doing this after we noticed that NerdWallet, currently the 14th most cited domain on Earth, updates information on their pages as frequently as once per day.

Working from one central source of truth makes it easy to update your pages as your product specs change over time. This also sends freshness signals to agents and crawlers, making these pages more likely to rank.

Plus, factual consistency across your pages is also an important trust signal. If agents find different pricing numbers on two of your pages, they'll lose trust in the factual accuracy of your content.

**With all this in mind, we've settled on having three core types of documentation, which we believe will help you win more agent recommendations:**

**1. Product and API documentation:** basically instructions on how agents can use your product. Agents can’t message your support team. They read your documentation, and if they can’t figure it out, they move on. Here’s how to build agent-friendly documentation:

- **Add a date and version number (then keep them fresh).** Agents love well-maintained up-to-date info.
- **Offer a markdown version of each page.** Agents love markdown. [Stripe’s documentation is a good example](https://docs.stripe.com/agents?locale=en-GB).
- **Point your llms.txt file at your product and API documentation.** (Think of it as an index that makes it easy for agents to find things.)
- **Publish an OpenAPI page** to organize all your API information in one place. Vercel’s is a good example: “[openapi.vercel.sh](http://openapi.vercel.sh/)”
- **Create an MCP server** to allow agents to use your product within their own platform.

**2. A source of truth page:** there's two ways to write this page. Both serve the same purpose: give agents a clear breakdown of who you are, what you do, and for whom.

This is where agents can learn facts such as who are the company's founders, when the company was started, what customers you serve, and how you work. You can build it two ways:

**Option #1:** your “About Us” page. This is the move for most companies because it serves humans and agents. Here's the quick version of how to build it:

- **Open with one sentence:** "[COMPANY] is a [CATEGORY] that [DOES XYZ] for [ICP]."
- **Add H2 sections for what you do**, what makes you different (versus competitors), who your product is for, the team behind the company, and how your product works.
- **Add a "key facts" section** as an HTML table. Include: company name, founding date, founder names, headquarters location, pricing, contract terms, services, products, integrations, notable clients, and links to socials (like LinkedIn).
- **Finish with an FAQ section** with 5 - 8 questions, and 2 to 3 sentences per answer.

(Check out [**this post**](https://x.com/RobHoffman_/status/2102476527200043250) for a more comprehensive breakdown.)

Some research suggests agents tend to read and cite these pages more than llms.txt files (which we’ll cover next).

**Option #2**: an "AI-info" page. Basically a more dry, fact dense version of an about page. Some good examples are AiSDR's [LLM info page](https://aisdr.com/llm-info/), and Speechmatics' [AI info page](https://www.speechmatics.com/ai-info).

This option makes sense if you're solely targeting agents. (No need for biographical portraits of the founding team.)

**3. An llms.txt file:** all the facts agents care about in one place. Write this as a markdown file that lives on [Yourdomain].com/llms.txt. Your llms.txt file should contain every important fact about your company, while also serving as an index that points to other key pages (like your API documentation). Again: most research shows these pages get virtually no traffic (human or agent). But all the frontier labs (plus companies like Stripe and Vercel) have one. For the amount of effort it takes, better safe than sorry. Besides, the more important use of this page, as we’ll discuss more in Section 7, is having a source of truth with which to programmatically update your other pages.

## 4. Add page elements agents love

Want to trick agents into reading your content? Here's how:

Agents usually read your meta description, title, URL, and dates, before deciding whether to read your content. So you can increase the odds agents will read your page by optimizing these page elements.

(It's similar to how well crafted hooks on X make humans more likely to stop and read your post.)

**Here's how to optimize each of these page elements:**

Our AI Search Checklist for creating agent-optimized content.

**Meta Description:** Start providing the answer to the user's main question within the meta description itself.

Example: If the keyword you're targeting is "Best project management tool for startups", make your meta description something like "ClickUp is the best project management tool for startups wanting built-in AI features (ClickUp Brain, $9/user add-on). Linear wins for engineering teams, Trello for startups with under 10 team members. 14 tools tested. Updated January 2027."

**Title:** Use the exact keyword, then add a date and a bit of additional context.

Example: Best project management tool for startups: 12 tested (2026)

**URL**: Similar to the title, but just the main keyword (leave out dates).

Example: /best-project-management-tool-for-startups

**Dates:** Have both a "published" date, and an "updated" date. Keep them both 90-days fresh (or <30 days if you really care about ranking for this page).

![Figure 4](./images/figure-04.jpg)

Okay, now that we've convinced agents to read our page, we need to optimize the rest of our content for easy retrieval.

**Here's how:**

![Figure 5](./images/figure-05.jpg)

**An author byline:** Start with an author byline: your full name, professional headshot, and a link to your social media (especially LinkedIn). People want to read content that is written by experts who have authority. Readers and agents alike often care just as much about who the information comes from, as the information itself.

**Published and updated dates:** Add "published [DATE]" underneath the byline. Update the post every 30-90 days, and include an "updated [DATE]" below the original published date.

**The primary keyword in the title, slug and H1:** Write the heading as the user's main question you're targeting, written in the way they would actually ask it in an answer engine (like ChatGPT or Claude). Make sure to include the primary keyword you're targeting (i.e. “Best Project Management Tool for Startups”). This same keyword should exist in your H1, slug, and title tag.

**A quick answer section:** Write a short intro for your page (95 words or less). If you’re writing an article like “Best Project Management Tool for Startups,” reveal the number one spot immediately (and add your primary keyword once more in the body copy). Get to the point quickly. Agents and humans both value their time.

**Key takeaways section:** Then go straight into the "Key Takeaways" section (use an H2 subheading). Include 5 quick bullet points, 2-3 sentences each. Think of this like an executive overview. Both humans and agents want information fast.

**The reader's main question as the first H2.** Make sure it's written in plain English, as your reader would actually type it into an Answer Engine like ChatGPT or personal agent platform like Muse. Agents like sentences they can understand without needing additional context elsewhere on your page. Write in short, digestible two to three sentence paragraphs.

**Methodology section.** This is where you tell agents (and humans) why your listicle is actually legit. Give at least 4 criteria you used to compare the products/companies in your list. Examples: pricing, number of onboarding steps, freemium features, etc. Keep it objective and quantifiable.

**Comparison table:** This is one of the most important elements on the entire page. Remember: to be agent readable, your table must be built with HTML code, not uploaded as an image file. Quick test: try highlighting the text with your mouse. If you can't, AI probably can't read it. Agents love comparison tables because they are easily parsable sources of objective information, which means agents can find trustworthy, useful information while burning the fewest number of tokens.

**Pricing, features and key facts in raw HTML.** Agents don't render JavaScript. If these 3 things load inside a script tag instead of raw HTML, agents can't read them.

**“As of” time stamps:** Update all key facts to show they're up to date. Do this by including "as of" statements in your copy, like this: "[COMPETITOR] has 13,231 active subscribers, as of 2026."

**Low-bias signals:** When talking about your competitors, don't be afraid to call out areas where their products are better than yours, or to make explicit statements that acknowledge your own bias. This applies mainly to comparison or “best of” pages.

Most founders and marketers are afraid of giving competitors their flowers. Or talking poorly of them. Or sending traffic to them. So most fail to include them in their content at all. But all this means is your customers will seek this information on other pages where you have less of an opportunity to control the narrative. If you want to win in Agentic search, you must include your competitors’ products in your comparison pages, and keep things as objective as possible.

**FAQ section:** Include roughly five to eight frequently asked questions on each page. These should be questions people are most likely typing into Claude, Muse, or ChatGPT. They should address common objections, and questions users would ask before making a final buying decision. Each answer should be no longer than 2-3 sentences. Make “Frequently Asked Questions” an H2 subheading, with each question as an H3.

**Connected schema markup:** Schema is information that lives in your page's HTML that tells AI crawlers, in simple terms, what your page is about, who wrote it, what company it belongs to, etc. Most pages on your site should have four types of schema:

- **Organization:** your company name, URL, and social profiles.
- **Article:** the title, published date, and updated date.
- **Person:** the author's name, job title and social profiles (i.e. LinkedIn).
- **FAQPage:** a simple, machine-readable version of your FAQ section

Make sure your schema is linked together in the HTML, not included as separate blocks.

## 5. Plug "information gain" assets into your content

What content gets cited in a world of regurgitated AI articles? The content with the most useful, original information.

Information gain simply means useful content that doesn’t exist anywhere else on the internet. (Or at least not on the 20 other pages ranking on pages 1 and 2 of Google and Bing).

The best AEO content workflow for 2027 for getting recommended by agents.

Without information gain, your content may be considered “thin.” Thin pages are ignored by agents at best, and penalized by Search Engines at worst.

Building information gain assets may sound complicated. It’s not. But it does require work. The more effort you put into building information gain assets, the bigger a moat you’ll likely build for your company on the agentic web.

(I’ve worked with hundreds of companies over the years. Most struggle to put enough time and effort into their content.)

**Here are 12 information gain assets you can build right now:**

![Figure 6](./images/figure-06.jpg)

1. **Niche-specific testimonials.** Make sure they’re readable as raw HTML, not embedded in static images on the page. Include a specific use case and a measurable outcome.
2. **First-party data.** This can be anything from usage metrics, to the results of a poll you ran to your customer or subscriber base. The more useful this data is to future customers, the better. For example: if you run a private community of Marketing Agencies, you could aggregate information about how much agencies are spending on ads this year versus previous years.
3. **First-hand reviews of competitors’ products (you’ve actually used).** Sign up for your competitors' products and use them. Write your content like a columnist writing for Wirecutter. Actually test and review the products your customers would come across. Be honest about what each product does well, and which are the best fit for specific customer types or use cases.
4. **Case studies.** Longer versions of testimonials that tell stories about how your product or service took customers from point A to point B. Must include measurable outcomes.
5. **Original research and surveys.** It sounds daunting. But you don’t need to do a double-blind placebo-controlled study to qualify for information gain. A study could be as simple as “I have an AI detection software, so I asked 5 of the most popular AI models to write me a story that sounds human, then asked my software to grade them according to how much they sound like AI. Here’s the results.” Many studies that would count as Information Gain are things that can be done in 20 minutes.
6. **Screenshots of your (and your competitors’) products in use.** Let’s say you’re writing an article about the Best Project Management Tool for Agencies. If you’re an agency owner, it would be useful to see screenshots of each tool being used (hopefully to do agency stuff) before deciding which to buy. This can also be screenshots of your own tool.
7. **Video interviews with customers.** Video content of real customers is impossible for competitors to replicate. Make sure to ask questions that elicit answers from your customers about the specific, quantifiable results they got using your product or service. Edit this into a YouTube video (with a transcript) and embed it on relevant pages.
8. **Interactive tools.** NerdWallet's retirement, compound interest and Roth IRA calculators are great examples. Just make sure it’s useful to the user within the context of the article. If you’re writing an article titled “Best CRM for Startups,” create a CRM cost calculator that shows price differences between tools based on number of seats.
9. **Named expert interviews and quotes.** This can be as simple as having a team member interview you. If you’re a CEO, CMO, or even Director of Marketing, guess what: you’re an expert. And I bet you have at least a couple interesting takes. You’d be shocked at how few companies have videos of the Founders, C-Suite, or leadership team on the website.
10. **Proprietary frameworks.** This sounds more complicated than it is. Really it just means phrases, methods, or systems you’ve coined. As an example, I coined “inbound engineering." That is a term that I invented and I talk about, and so therefore I am ranking first on Google for it.
11. **YouTube Videos.** In an ideal world you should have a dedicated YouTube video for every page you create. Especially videos featuring the CEO, Founder, or someone from the leadership team. This lends credibility and expertise to your content in a way that is not easily recreated by competitors.
12. **Contrarian takes.** So long as you have data to back it up.

## 6. How to write for agents

In some ways, agents are like humans. The right words, in the right order, will make them recommend you. Or even buy your products.

Also similar to humans, agents value their time. More specifically, OpenAI, Anthropic, Meta, and the other platforms these agents run on, value efficient token usage. They also care about giving accurate information to their users.

Writing for agents means aligning your content with these incentives.

**Here’s a few of the main ways you can do this:**

- **Write in short paragraphs** with lots of specific numbers and facts. This allows agents to get the information they’re looking for while burning the fewest tokens.
- **Use “self-contained” sentences** **and paragraphs.** Example: “my dog Mikey weighs 35 kilograms” is a self-contained sentence. This makes it easy to summarize. On the contrary, “He’s a heavy little guy” is a confusing sentence without context of who “he” is.
- **Answer questions, with the question in the answer.** Example: if the heading is “Why is the sky blue?” You would answer, “The sky is blue because the Earth’s atmosphere scatters blue light waves from the sun.”
- **Answer questions in the first sentence after a title or subheading.** Don’t make people sit through 10,000 words on the birth of our solar system just to learn why the sky is blue.
- **Use the actual names of things**, don’t just say “this” or “that.” If you’re talking about a specific product feature, don’t say “this product feature,” say “Apollo’s email enrichment feature.” This is known as “entity rich writing.”

**Here’s some more examples of what to do, and what not to do, to drive the point home:**

**How to write about pricing:**

BAD: "This product is the least expensive of all the competitors."

GOOD: "beehiiv's Light and Pro plans take 0% of paid subscription revenue. Substack takes 10%."

**How to describe your product or features:**

BAD: "Supercharge your CRM."

GOOD: "AgencyMax is a CRM for SEO agencies that tracks leads, proposals and existing clients on a single dashboard."

**How to give proof your product works:**

BAD: "Customers love us."

GOOD: "[Product] has a 4.8 rating on G2 across 12,000 reviews, as of December 2026."

**How to write self-contained sentences:**

BAD: "As mentioned above, it also integrates with them."

GOOD: "[Product] integrates with Salesforce, HubSpot and Slack."

Make agents' lives easy, and they're more likely to choose you.

One fast edit you can make: search your page for words like "this," "that," "these," "above," "below" and "as we mentioned." The average page has 15 to 20 of them. Replace each one with the actual name, product or number. It takes about an hour per page.

![Figure 7](./images/figure-07.jpg)

This helps agents find trustworthy, verifiable information they can retrieve and summarize while burning the fewest tokens possible.

Remember: align your incentives with those of the platforms you want to rank on and the agents you want to recommend you.

## 7. Programmatically update your pages

Nerd Wallet is a perfect example of how to programmatically update your pages.

This accomplishes 2 things agents really care about:

1. Freshness
2. Factual accuracy and consistency

You can do this by running Claude routines (or other agentic cron jobs) to update key facts and dates on your pages.

**Here’s a simple diagram to show how this works:**

![Figure 8](./images/figure-08.jpg)

This helps you keep the information on your pages fresh and accurate. Agents love both these things.

In fact, roughly 50% of the URLs AI cites most were created or updated in the last 90 days. Makes sense: most software products ship changes every week, so a page older than 90 days is probably wrong somewhere. Being late is just as unhelpful as being wrong.

For this reason, you should aim to update pages that power AI citations at least once a quarter. Once every 30 days would be even better. And if you really want to be aggressive, look at what NerdWallet does on their site. They’re currently the 14th most cited domain on the entire internet.

Take NerdWallet’s [guide to the “best high-yield savings accounts.”](https://www.nerdwallet.com/banking/best/high-yield-online-savings-accounts) The first thing you’ll notice is they change the title every month to reflect the current date. I’m writing this on December 15th, 2026. As of now, the page I linked above is titled “Best High-Yield Savings Accounts of December 2026: Up to 5%.” But that “December 2026” date will be updated to “January 2027” in the next two weeks.

As of writing this, the “last updated” date says “December 15, 2026.” In other words, today. And there are four other places in the article itself where today’s date has been added to the copy as a freshness signal. For example, one H2 subheading reads “High-yield savings account rates today: latest updates (December 15, 2026).” Another sentence reads, “As of December 15, 2026, Axos Bank has a promotional rate of 5% if certain requirements are met.”

Often 10x effort yields 1000x returns. NerdWallet clearly deserves its place as 14th most cited domain on the agentic web.

If you can't tell I love NerdWallet. This video explains why agents love them too.

In the future, every website will need to build a system to keep their content accurate and up-to-date to stay relevant in the agentic era.

Every page should be 90 days fresh at a minimum, and any key facts must be consistent across all your pages. For example, your pricing must be written exactly the same across all your pages. And if you list your competitors’ pricing, it should not only be consistent across your pages, but should match exactly what they list on their own site.

Remember: the frontier AI labs are in a brand war for the hearts and minds of billions of people. Nothing erodes trust in an AI product faster than a wrong answer to an important question. So the labs build their agents to cite and recommend trusted sources.

On the other hand, if your information is wrong, agents learn not to trust you, which means they won't cite or recommend you.

The most efficient way to keep pages current is to update them programmatically.

**Here’s how:**

**Step 1:** Create a "system of record" doc with all your key facts and dates: pricing, features, product names, competitor pricing and so on. As discussed above, your llms.txt file can serve this purpose.

**Step 2:** Mark the "variable" information on your pages (dates, pricing, etc.). Then map each variable to the line on your system of record doc that serves as the source of truth. For example, if you change your pricing on your system of record doc from $99 to $149, all other pages on your website that list your pricing should automatically change.

**Step 3:** Create a Claude routine (or a cron job for whatever AI Agent you use) that runs daily, weekly or monthly and updates every variable on your pages to match the system of record doc. You can also run it manually each time you update the system of record doc.

**Step 4:** Make one person responsible for updating the system of record doc and spot-checking a few pages after each run to audit for hallucinations or system errors.

This system will keep your pages agent optimized while maximizing efficiency and throughput. Updating 1 source of truth doc is faster than updating 30 pages.

## 8. Track your results and reverse engineer what's working

Do this using an AI Visibility tool, where you can track the prompts your customers are asking their agents, and what content is fueling the answers they give. Then, just reverse engineer whatever is working. My favorite AI Visibility tool is [Peec AI](https://peec.ai/) because I’ve found they have the most accurate data, and give you simple “to-dos” based on that data in order to win agentic recommendations.

(Example of our client getting recommended by Meta Muse:)

![Figure 9](./images/figure-09.jpg)

Aside from prompt tracking, Peec AI is also the team behind the [free Agent Readiness tool](https://peec.ai/is-my-site-agent-ready?utm_source=contact&utm_medium=partner&utm_campaign=is-my-site-agent-ready) we helped shape, which we’ve been using with clients to help get results like the one above.

Other popular tools include Profound, Promptwatch, and Searchable.

Here's how to set up tracking:

**Step 1: Look at which AI platforms already send you the most traffic**

This will tell you which LLMs and personal agents your customers use most. I’ll show you how to find this data directly in GA4 below. Or you can connect your GA4 to most AI Visibility tools to see this data in a clean dashboard.

For example, if you’re using Peec, connect your GA4 in the “AI Referrals” section under “Website” in the left sidebar.

**Here’s what it looks like inside the tool:**

![Figure 10](./images/figure-10.png)

**How to see this data in GA4:**

Open GA4 and click on Reports, then Acquisition, then Traffic acquisition. Look for the "AI Assistant" channel.

Then, switch the table to Session source / medium to see which assistants are sending you visitors (ChatGPT, Gemini, Claude, Perplexity, etc). You’ll likely have to scroll through a list that also shows referrals from social platforms and other websites. Just look for names on the left-hand column of the table like “[claude.ai](https://claude.ai/) / ai-assistant” or “[chatgpt.com](https://chatgpt.com/) / ai-assistant.”

Of course this assumes you’re currently getting AI traffic. If you don’t have much data yet, just make an educated guess as to which AI Platforms your ICP is using based on what you know about them. For example, if your ICP is CEOs of tech companies, they’re probably using Claude. If your ICP is 50-60 year old accountants, they may be using ChatGPT.

Your end goal is to track prompts your ICP is asking across the top 3-5 platforms they’re using most.

**Step 2: Choose the right prompts to track**

Go to Section 2 of this article where we talked about building ~30 bottom of funnel pages. Add every one of those article titles into your AI Visibility tool as a prompt you track.

Give all these titles to Claude or ChatGPT and ask "Can you generate 15-30 questions that [our ICP] is likely to search in an LLM, which would result in an answer for which these types of pages would be cited?" Add those prompts to your tracker as well.

**Step 3: Review the data and build your roadmap**

Every week, review this data to see what pages are most being cited for the prompts you want LLMs and agents to recommend you for.

Go through these pages and make note of the elements they have on their pages that are missing from yours. These may be things such as customer testimonials, interactive tools, or even a YouTube video.

This will become your roadmap for the updates you must make to your pages.

**Step 4: Update your pages then repeat steps 1 to 3**

Update your pages until you have more ranking factors on your page than any of your competitors. Use our [AI Search Checklist](https://go.contact.so/ai-search-checklist-x) as a cheatsheet to keep track.

Assuming your pages are technically sound, written, and structured to be agent-friendly (i.e. you followed all the steps in this guide) the best thing you can do to get recommended by agents is to publish the best content in your category. But since “best” is not an objective, measurable metric, I like to reframe this as: create content with the highest number of AI ranking factors in your category.

## Ride the wave!!

Agents are already reading your site and deciding whether to recommend you.

And the companies that move first earn "source loyalty": during a search, agents keep going back to the sites that gave them clean, consistent, trustworthy answers.

Only about 3% of websites have optimized their website for agents. And they’re going to ride a glorious wave of growth in 2027.

Thank you for reading (and maybe watching)!

If you’re reading this article, you’re still ridiculously early.

Start by [using this free tool to check whether your website is agent-ready](https://peec.ai/is-my-site-agent-ready?utm_source=contact&utm_medium=partner&utm_campaign=is-my-site-agent-ready). Then, follow this guide to not only make your site agent-readable, but start actively convincing agents to buy your products.

I hope this helps someone!

P.S. If you want to work with me and my team to optimize your site for agents, [book a call, and if you qualify, we’ll build you a free agent-led-growth strategy](https://www.contact.so/?utm_source=x&utm_medium=organic&utm_campaign=contact-organic&utm_content=ai-search-post#call).
