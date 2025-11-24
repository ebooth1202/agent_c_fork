import logging
from typing import Dict, Any, List, Optional, TYPE_CHECKING

from agent_c.tools import Toolset, agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class PubMedTools(Toolset):
    """
    Toolset for searching PubMed articles via the NCBI E-utilities API.
    """
    CACHE_EXPIRY = 86400  # 1 day

    dependencies = [
        DependencySpec(package="aiohttp", spec=">=3.9,<4")
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='pubmed')
        self.logger: logging.Logger = logging.getLogger(__name__)
        self.base_url = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils'

    @agentc_tool()
    async def get_articles(
            self,
            context: 'InteractionContext',
            query: str,
            max_results: int = 10
    ) -> Dict[str, Any]:
        """
        Search PubMed for medical literature and research articles.

        Use this tool when the user asks for medical research, scientific articles,
        or academic literature on health topics. PubMed contains millions of
        biomedical literature citations.

        Args:
            query: Search query to find medical literature in PubMed
            max_results: Maximum number of results to return (default: 10)

        Returns:
            Dictionary containing list of articles with titles, authors, and abstracts
        """
        try:
            import aiohttp
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use PubMed search, aiohttp must be installed"
            )
            return {"error": "Missing dependency: aiohttp"}

        # Get API key from user environment (optional but recommended)
        api_key = context.chat_user.get_env('PUBMED_API_KEY')

        # Create cache key for this query
        cache_key = f"{context.chat_user.user_id}:pubmed:search:{query}:{max_results}"

        # Check if we have cached results
        cached_result = context.tool_cache.get(cache_key)
        if cached_result:
            self.logger.info(f"Using cached PubMed results for query: {query}")
            return cached_result

        try:
            # Search and fetch articles
            articles = await self.search_articles(query, max_results, api_key)

            # Format the result
            result = {"articles": articles}

            # Cache the result
            context.tool_cache.set(cache_key, result, self.CACHE_EXPIRY)

            return result

        except Exception as e:
            self.logger.error(f"Error searching PubMed: {str(e)}")
            await context.send_tool_error(
                self.name,
                f"Failed to search PubMed: {str(e)}"
            )
            return {"error": f"Failed to search PubMed: {str(e)}"}

    async def search_articles(
            self,
            query: str,
            max_results: int = 10,
            api_key: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Search for articles in PubMed and fetch their details.

        Args:
            query: The search term
            max_results: Maximum number of results to return
            api_key: Optional NCBI API key for higher rate limits

        Returns:
            List of article details
        """
        # Step 1: Search for article IDs
        pmids = await self._search_pubmed_ids(query, max_results, api_key)

        if not pmids:
            return []

        # Step 2: Get article details
        return await self._fetch_article_details(pmids, api_key)

    async def _search_pubmed_ids(
            self,
            query: str,
            max_results: int,
            api_key: Optional[str] = None
    ) -> List[str]:
        """
        Search PubMed for article IDs matching the query.

        Args:
            query: The search term
            max_results: Maximum number of results
            api_key: Optional NCBI API key

        Returns:
            List of PubMed IDs (PMIDs)
        """
        import aiohttp

        search_url = f"{self.base_url}/esearch.fcgi"
        params = {
            'db': 'pubmed',
            'term': query,
            'retmax': str(max_results),
            'retmode': 'json'
        }

        if api_key:
            params['api_key'] = api_key

        async with aiohttp.ClientSession() as session:
            async with session.get(search_url, params=params) as response:
                if response.status != 200:
                    error_text = await response.text()
                    self.logger.error(f"PubMed search error: {error_text}")
                    raise RuntimeError(f"PubMed API error: {response.status}")

                data = await response.json()
                return data.get('esearchresult', {}).get('idlist', [])

    async def _fetch_article_details(
            self,
            pmids: List[str],
            api_key: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Fetch details for a list of PubMed article IDs.

        Args:
            pmids: List of PubMed IDs to fetch details for
            api_key: Optional NCBI API key

        Returns:
            List of article details
        """
        import aiohttp

        if not pmids:
            return []

        summary_url = f"{self.base_url}/esummary.fcgi"
        params = {
            'db': 'pubmed',
            'id': ','.join(pmids),
            'retmode': 'json'
        }

        if api_key:
            params['api_key'] = api_key

        async with aiohttp.ClientSession() as session:
            async with session.get(summary_url, params=params) as response:
                if response.status != 200:
                    error_text = await response.text()
                    self.logger.error(
                        f"PubMed summary error: {error_text}. PubMed API error: {response.status}"
                    )
                    return []

                data = await response.json()
                result = data.get('result', {})

                articles = []
                for pmid in pmids:
                    article_data = result.get(pmid, {})
                    if article_data:
                        authors = []
                        for author in article_data.get('authors', []):
                            if isinstance(author, dict) and 'name' in author:
                                authors.append(author['name'])

                        articles.append({
                            'title': article_data.get('title', ''),
                            'authors': authors,
                            'journal': article_data.get('fulljournalname', ''),
                            'pubDate': article_data.get('pubdate', ''),
                            'doi': article_data.get('elocationid', ''),
                            'abstract': article_data.get('abstract', ''),
                            'pmid': pmid
                        })

                return articles
