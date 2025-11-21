# National Library of Medicine (NLM) Tools

This module provides tools for accessing medical research and clinical trial data from the National Library of Medicine's databases.

## Available Tools

### PubMedTools
Search and retrieve medical literature and research articles from PubMed, which contains millions of biomedical literature citations.

**Tool Methods:**
- `get_articles`: Search PubMed for articles by query

### ClinicalTrialsTools
Search for clinical trials from ClinicalTrials.gov by medical condition and optional geographic location.

**Tool Methods:**
- `get_trials`: Search for clinical trials by condition and location

## API Key Setup

An NCBI API key is **optional** but **recommended** for PubMed searches to get higher rate limits.

### How to Get an API Key

1. Go to https://account.ncbi.nlm.nih.gov/settings/
2. Create an NCBI account if you don't have one
3. Generate an API key in your account settings
4. Set the environment variable: `PUBMED_API_KEY=your_key_here`

**Note:** The same API key works for both PubMed and ClinicalTrials.gov APIs.

### Rate Limits

- **Without API key**: 3 requests per second
- **With API key**: 10 requests per second

## Dependencies

Both tools require the `aiohttp` package (v3.9 or later), which will be automatically installed if missing.

## Usage Notes

- Results are cached to minimize API calls
  - PubMed: 24 hours
  - Clinical Trials: 1 hour
- Both tools work asynchronously for better performance
- Error messages are sent to users via the notification system
- Geographic filtering for clinical trials uses city, state, or country names
