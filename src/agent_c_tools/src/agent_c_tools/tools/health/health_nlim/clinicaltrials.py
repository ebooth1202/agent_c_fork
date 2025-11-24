import logging
from typing import Dict, Any, List, Optional, TYPE_CHECKING

from agent_c.tools import Toolset, agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class ClinicalTrialsTools(Toolset):
    """
    Toolset for searching clinical trials via the ClinicalTrials.gov API.
    """
    dependencies = [
        DependencySpec(package="aiohttp", spec=">=3.9,<4")
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='clinical_trials')
        self.logger: logging.Logger = logging.getLogger(__name__)
        self.base_url = 'https://clinicaltrials.gov/api/v2/studies'

    @agentc_tool()
    async def get_trials(
            self,
            context: 'InteractionContext',
            condition: str,
            location: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Search for clinical trials based on medical condition and optional location.

        Use this tool when the user asks about clinical trials, medical studies,
        or research opportunities for a specific condition. You can optionally
        filter by geographic location.

        Args:
            condition: Medical condition to search for clinical trials
            location: Geographic location to filter trials (e.g., "New York", "Boston")

        Returns:
            Dictionary containing list of clinical trials with details
        """
        try:
            import aiohttp
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use clinical trials search, aiohttp must be installed"
            )
            return {"error": "Missing dependency: aiohttp"}

        # Create cache key for this query
        cache_key = f"{context.chat_user.user_id}:trials:search:{condition}:{location or 'any'}"

        # Check if we have cached results
        cached_result = context.tool_cache.get(cache_key)
        if cached_result:
            self.logger.info(
                f"Using cached Clinical Trials results for condition: {condition}, location: {location}"
            )
            return cached_result

        try:
            # Search for trials
            trials = await self.search_trials(condition, location)

            # Format the result
            result = {"trials": trials}

            # Cache the result (1 hour)
            context.tool_cache.set(cache_key, result, 3600)

            return result

        except Exception as e:
            self.logger.error(f"Error searching Clinical Trials: {str(e)}")
            await context.send_tool_error(
                self.name,
                f"Failed to search Clinical Trials: {str(e)}"
            )
            return {"error": f"Failed to search Clinical Trials: {str(e)}"}

    async def search_trials(
            self,
            condition: str,
            location: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Search for clinical trials based on condition and optional location.

        Args:
            condition: The medical condition
            location: Optional geographic location

        Returns:
            List of clinical trial details
        """
        import aiohttp

        url = self.base_url
        params = {'query.cond': condition}

        if location:
            params['query.locn'] = location

        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params) as response:
                if response.status != 200:
                    error_text = await response.text()
                    self.logger.error(f"Clinical Trials search error: {error_text}")
                    raise RuntimeError(f"Clinical Trials API error: {response.status}")

                data = await response.json()
                # TODO: data contains a nextPageToken. We're not using it. But we could in the future.
                studies = data.get('studies', [])

                formatted_trials = []
                for study in studies:
                    formatted_trial = {
                        'nctId': study.get('protocolSection', {}).get('identificationModule', {}).get('nctId', ''),
                        'title': study.get('protocolSection', {}).get('identificationModule', {}).get('briefTitle', ''),
                        'status': study.get('protocolSection', {}).get('statusModule', {}).get('overallStatus', ''),
                        'phase': study.get('protocolSection', {}).get('designModule', {}).get('phases', []),
                        'conditions': study.get('protocolSection', {}).get('conditionsModule', {}).get('conditions', []),
                        'locations': self._extract_locations(study),
                        'lastUpdated': study.get('protocolSection', {}).get('statusModule', {}).get('lastUpdateSubmitDate', '')
                    }
                    formatted_trials.append(formatted_trial)

                return formatted_trials

    def _extract_locations(self, study: Dict[str, Any]) -> List[str]:
        """Extract location information from study data."""
        locations = []
        try:
            location_data = study.get('protocolSection', {}).get('contactsLocationsModule', {}).get('locations', [])
            for loc in location_data:
                facility = loc.get('facility', {}).get('name', '')
                city = loc.get('city', '')
                state = loc.get('state', '')
                country = loc.get('country', '')

                location_str = ', '.join(filter(None, [facility, city, state, country]))
                if location_str:
                    locations.append(location_str)
        except Exception as e:
            self.logger.error(f"Error extracting locations: {str(e)}")

        return locations
