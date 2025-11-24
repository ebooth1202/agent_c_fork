"""LinkedIn Tools - Interface for interacting with LinkedIn profiles."""

from typing import Any, Optional, Dict, TYPE_CHECKING

from agent_c.tools import Toolset, agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from linkedin_api import Linkedin


class LinkedInTools(Toolset):
    """
    LinkedInTools provides an interface for the agent to interact with LinkedIn profiles.
    Allows fetching and caching LinkedIn profile information for analysis.
    
    Note: This is a DEMO tool. Users must provide LINKEDIN_UID and LINKEDIN_PASSWORD
    in their user configuration or environment variables.
    """

    dependencies = [
        DependencySpec(package="linkedin-api", import_name="linkedin_api", spec=">=2.0.0")
    ]

    def __init__(self, **kwargs):
        """Initialize LinkedInTools."""
        super().__init__(**kwargs, name='linkedin')

    def _get_linkedin_client(self, context: 'InteractionContext') -> Optional['Linkedin']:
        """
        Get or create a LinkedIn API client for the current user.
        
        Args:
            context: The interaction context
            
        Returns:
            Linkedin client instance or None if credentials are missing
        """
        # Check if we already have a client cached for this user
        mem_cache = context.chat_user.tool_memcache(self.name)
        if 'linkedin_client' in mem_cache:
            return mem_cache['linkedin_client']

        # Get credentials from user config or environment
        tool_config = context.chat_user.tool_config(self.name)
        username = tool_config.get('LINKEDIN_UID') or context.chat_user.get_env('LINKEDIN_UID')
        password = tool_config.get('LINKEDIN_PASSWORD') or context.chat_user.get_env('LINKEDIN_PASSWORD')

        if not username or not password:
            return None

        # Just-in-time import
        try:
            from linkedin_api import Linkedin
        except ImportError:
            context.notifier.send_tool_error(
                self.name,
                "> [!WARNING]\n> In order to use the LinkedIn tool, the 'linkedin-api' must be installed on the system"
            )
            return None

        try:
            # Create and cache the client
            client = Linkedin(username, password, refresh_cookies=True)
            mem_cache['linkedin_client'] = client
            return client
        except Exception as e:
            self.logger.error(f"Failed to initialize LinkedIn client: {e}")
            context.notifier.send_tool_error(
                self.name,
                f"Failed to initialize LinkedIn client: {str(e)}"
            )
            return None

    def _get_profile_from_config(self, context: 'InteractionContext') -> Optional[str]:
        """Get the user's own LinkedIn profile name from config."""
        tool_config = context.chat_user.tool_config(self.name)
        return tool_config.get('LINKEDIN_PROFILE') or context.chat_user.get_env('LINKEDIN_PROFILE')

    @agentc_tool()
    async def get_profile(
        self,
        context: 'InteractionContext',
        profile_name: str
    ) -> Any:
        """
        Fetch a LinkedIn profile by name and return the profile data.
        
        Use 'CURRENT_USER' as the profile_name to fetch the current user's own profile.
        Profile data is cached to avoid repeated API calls.
        
        Args:
            profile_name: The LinkedIn profile name to fetch (e.g., 'john-doe-123').
                         Use 'CURRENT_USER' to fetch the authenticated user's profile.
        """
        # Handle CURRENT_USER special case
        original_profile_name = profile_name
        if profile_name.upper().replace(" ", "").startswith('CURRENT_USER'):
            profile_name = self._get_profile_from_config(context)
            if not profile_name:
                return ("Error: Cannot fetch CURRENT_USER profile. Please set LINKEDIN_PROFILE "
                       "in your tool configuration or environment variables.")

        # Normalize profile name
        profile_name = profile_name.replace(" ", "")

        # Check cache (use user-specific cache key)
        cache_key = f"{context.chat_user.user_id}:linkedin://{profile_name}"
        cached_profile = context.tool_cache.get(cache_key)
        if cached_profile is not None and cached_profile != {}:
            self.logger.debug(f"Returning cached profile for {profile_name}")
            return cached_profile

        # Get LinkedIn client
        client = self._get_linkedin_client(context)
        if client is None:
            return ("Error: LinkedIn credentials not configured. Please set LINKEDIN_UID and "
                   "LINKEDIN_PASSWORD in your tool configuration or environment variables.")

        # Keys that are useful for the model
        wanted_keys = [
            'summary', 'industryName', 'lastName', 'locationName', 'student',
            'geoCountryName', 'firstName', 'geoLocationName', 'location', 'headline',
            'displayPictureUrl', 'profile_id', 'public_id', 'experience',
            'education', 'languages', 'publications', 'certifications',
            'volunteer', 'honors', 'projects'
        ]

        try:
            profile = client.get_profile(profile_name)
            
            # Filter to wanted keys only
            profile_data = {k: v for k, v in profile.items() if k in wanted_keys}
            
            # Cache the profile data (expires in 1 hour by default)
            context.tool_cache.set(cache_key, profile_data, expire=3600)
            
            self.logger.info(f"Successfully fetched LinkedIn profile: {profile_name}")
            return profile_data

        except Exception as e:
            error_msg = f"Error fetching LinkedIn profile '{profile_name}': {str(e)}"
            self.logger.error(error_msg)
            return error_msg
