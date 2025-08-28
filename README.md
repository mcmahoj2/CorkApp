Package to scrape news info about Cork off a website.

## Objective

Expose an API endpoint (hosted in a container on Cloud Run)
that scrapes the headlines and article content from (for now)
Cork Beo. Returns the HTML of the page to an LLM (Gemini via n8n)
for summarising and presentation via email.

## Extensions:

1. - Cache headlines and content between calls.
2. - Call another app running an LLM or SLM for summary.
3. - Find a better way to extract from HTML (use Parser?).
4. - Scrape RTE News, r/Cork, find other news about Cork via internet searches?
5. - Search for news on other locations.
