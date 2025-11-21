"""
Unified Web Search Tools - Master class for all web search functionality.

This module provides a unified interface for all web search engines,
handling routing, configuration, and standardized responses across
different search providers.
"""

from typing import Dict, List, Optional, Any, Union
from datetime import datetime
from agent_c.util.structured_logging import get_logger
from agent_c.tools import agentc_tool, Toolset
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

from .base.models import (
    SearchParameters, SearchType, SafeSearchLevel, SearchDepth,
    SearchResponse, WebSearchConfig, EngineCapabilities
)
from .base.registry import get_global_registry
from .base.router import EngineRouter
from .base.validator import ParameterValidator
from .base.error_handler import ErrorHandler
from .base.config_manager import get_config_manager, validate_web_search_configuration
from .engines import (
    create_google_serp_engine, create_tavily_engine,
    create_wikipedia_engine, create_news_api_engine, create_hacker_news_engine
)

logger = get_logger(__name__)


class WebSearchTools(Toolset):
    """
    Unified web search toolset providing access to multiple search engines
    through a single, consistent interface.
    
    This toolset automatically routes search requests to the most appropriate
    engine based on query analysis, search type, and engine availability.
    """
    
    dependencies = [
        DependencySpec(package="google-search-results", import_name="serpapi", spec=">=2.4"),
        DependencySpec(package="tavily-python", import_name="tavily", spec=">=0.3"),
    ]
    
    def __init__(self, **kwargs):
        """Initialize the unified web search toolset."""
        super().__init__(**kwargs, name='web_search')
        
        # Initialize core components
        self.registry = get_global_registry()
        self.router = EngineRouter(self.registry)
        self.validator = ParameterValidator()
        self.error_handler = ErrorHandler()
        self.config_manager = get_config_manager()
        
        # Register all available engines
        self._register_engines()
        
        # Validate configuration and log status
        self._validate_and_log_configuration()
        
        logger.info("WebSearchTools initialized successfully")
    
    def _register_engines(self) -> None:
        """Register all available search engines."""
        engines_to_register = [
            ('google_serp', create_google_serp_engine),
            ('tavily', create_tavily_engine),
            ('wikipedia', create_wikipedia_engine),
            ('newsapi', create_news_api_engine),
            ('hackernews', create_hacker_news_engine)
        ]
        
        for engine_name, factory_func in engines_to_register:
            try:
                engine = factory_func()
                self.registry.register_engine_instance(engine_name, engine)
                logger.info(f"Registered engine: {engine_name}")
            except Exception as e:
                logger.error(f"Failed to register engine {engine_name}: {e}")
    
    def _validate_and_log_configuration(self) -> None:
        """Validate configuration and log status information."""
        try:
            is_valid, error_messages = validate_web_search_configuration()
            
            if is_valid:
                config_status = self.config_manager.get_configuration_status()
                logger.info(f"Web search configuration valid. Available engines: {config_status.available_engines}")
                
                # Log missing optional configurations
                if config_status.missing_api_keys:
                    logger.info(f"Optional API keys not configured: {config_status.missing_api_keys}")
                    logger.info("Run get_engine_info() for setup instructions")
            else:
                logger.warning("Web search configuration issues detected:")
                for error in error_messages:
                    logger.warning(f"  - {error}")
                logger.warning("Run get_engine_info() for detailed configuration status")
                
        except Exception as e:
            logger.error(f"Configuration validation failed: {e}")
    
    def get_configuration_summary(self) -> str:
        """Get a human-readable configuration summary."""
        return self.config_manager.get_configuration_summary()
    
    @agentc_tool()
    async def web_search(
        self,
        query: str,
        engine: str = 'auto',
        search_type: str = 'web',
        max_results: int = 10,
        safesearch: str = 'moderate',
        language: str = 'en',
        region: str = 'us',
        include_domains: Optional[List[str]] = None,
        exclude_domains: Optional[List[str]] = None,
        search_depth: str = 'standard',
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: int = 1,
        include_images: bool = False
    ) -> Dict[str, Any]:
        """
        Perform a comprehensive web search across multiple search engines.
        
        Automatically selects the best engine based on your query and search type.
        Returns standardized search results from the selected engine.
        
        Args:
            query: The search query to perform
            engine: Specific search engine to use (duckduckgo, google_serp, tavily, wikipedia, 
                   newsapi, hackernews) or "auto" for automatic selection
            search_type: Type of search (web, news, trends, flights, events, research, 
                        educational, tech_community, financial)
            max_results: Maximum number of search results to return (1-100)
            safesearch: Safe search level for adult content filtering (on, moderate, off)
            language: Language code for search results (e.g., "en", "es", "fr")
            region: Region code for localized results (e.g., "us", "uk", "ca")
            include_domains: List of domains to include in search results
            exclude_domains: List of domains to exclude from search results
            search_depth: Search depth level for engines that support it (basic, standard, advanced)
            start_date: Start date for date-filtered searches (YYYY-MM-DD)
            end_date: End date for date-filtered searches (YYYY-MM-DD)
            page: Page number for paginated results
            include_images: Include image results where supported
        """
        try:
            # Build parameters dict for internal processing
            kwargs = {
                'query': query,
                'engine': engine,
                'search_type': search_type,
                'max_results': max_results,
                'safesearch': safesearch,
                'language': language,
                'region': region,
                'include_domains': include_domains,
                'exclude_domains': exclude_domains,
                'search_depth': search_depth,
                'start_date': start_date,
                'end_date': end_date,
                'page': page,
                'include_images': include_images
            }
            
            # Validate and normalize parameters
            params = self._build_search_parameters(kwargs)
            
            # Route to appropriate engine
            engine_name = self.router.route_search_request(params)
            engine = self.registry.get_engine(engine_name)
            
            if not engine:
                raise Exception(f"Engine {engine_name} not available")
            
            # Execute search
            response = engine.execute_search(params)
            
            # Return as dict - framework will serialize
            return response.to_dict()
            
        except Exception as e:
            # Check if this is a configuration error
            error_message = str(e)
            if 'api key' in error_message.lower() or 'not configured' in error_message.lower():
                # Provide configuration-specific error response
                config_status = self.config_manager.get_configuration_status()
                error_response = {
                    'success': False,
                    'error': 'Configuration Error',
                    'message': error_message,
                    'query': query,
                    'available_engines': config_status.available_engines,
                    'suggestion': 'Run get_engine_info() to see configuration status and setup instructions'
                }
                
                # Add specific setup instructions if available
                if engine != 'auto' and engine in config_status.engine_configs:
                    engine_config = config_status.engine_configs[engine]
                    if engine_config.configuration_hints:
                        error_response['setup_instructions'] = engine_config.configuration_hints
                
                return error_response
            else:
                # Use standard error handling for other errors
                error_response = self.error_handler.handle_search_error(e, query)
                return error_response
    
    @agentc_tool()
    async def news_search(
        self,
        query: str,
        engine: str = 'auto',
        max_results: int = 10,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        language: str = 'en'
    ) -> Dict[str, Any]:
        """
        Search for news articles using news-specific search engines.
        
        Optimized for finding current news articles with news-focused engines like NewsAPI.
        
        Args:
            query: The news search query to perform
            engine: Specific news engine to use (newsapi, google_serp) or "auto"
            max_results: Maximum number of news articles to return (1-100)
            start_date: Start date for news search (YYYY-MM-DD)
            end_date: End date for news search (YYYY-MM-DD)
            language: Language code for news results
        """
        # Delegate to web_search with news type
        return await self.web_search(
            query=query,
            engine=engine,
            search_type='news',
            max_results=max_results,
            start_date=start_date,
            end_date=end_date,
            language=language
        )
    
    @agentc_tool()
    async def educational_search(
        self,
        query: str,
        engine: str = 'auto',
        max_results: int = 10,
        language: str = 'en'
    ) -> Dict[str, Any]:
        """
        Search for academic and educational content.
        
        Optimized for educational content using engines like Wikipedia and Tavily.
        
        Args:
            query: The educational search query to perform
            engine: Specific educational engine to use (wikipedia, tavily, google_serp) or "auto"
            max_results: Maximum number of educational results to return (1-50)
            language: Language code for educational content
        """
        # Delegate to web_search with educational type
        return await self.web_search(
            query=query,
            engine=engine,
            search_type='educational',
            max_results=max_results,
            language=language
        )
    
    @agentc_tool()
    async def research_search(
        self,
        query: str,
        engine: str = 'auto',
        search_depth: str = 'advanced',
        max_results: int = 5,
        include_domains: Optional[List[str]] = None,
        exclude_domains: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Perform deep research search with content analysis capabilities.
        
        Uses advanced search engines like Tavily for comprehensive research with full content extraction.
        
        Args:
            query: The research query to perform
            engine: Specific research engine to use (tavily, google_serp) or "auto"
            search_depth: Depth of research analysis (basic, standard, advanced)
            max_results: Maximum number of research results to return (1-20)
            include_domains: Specific domains to include in research
            exclude_domains: Domains to exclude from research
        """
        # Delegate to web_search with research type
        return await self.web_search(
            query=query,
            engine=engine,
            search_type='research',
            search_depth=search_depth,
            max_results=max_results,
            include_domains=include_domains,
            exclude_domains=exclude_domains
        )
    
    @agentc_tool()
    async def tech_search(
        self,
        query: str,
        engine: str = 'auto',
        max_results: int = 10
    ) -> Dict[str, Any]:
        """
        Search for technology and programming related content.
        
        Optimized for tech community content using engines like Hacker News.
        
        Args:
            query: The tech search query to perform
            engine: Specific tech engine to use (hackernews, tavily, google_serp) or "auto"
            max_results: Maximum number of tech results to return (1-50)
        """
        # Delegate to web_search with tech_community type
        return await self.web_search(
            query=query,
            engine=engine,
            search_type='tech_community',
            max_results=max_results
        )
    
    @agentc_tool()
    async def flights_search(
        self,
        departure_id: str,
        arrival_id: str,
        outbound_date: str,
        return_date: Optional[str] = None,
        currency: str = 'USD',
        search_locale: str = 'us'
    ) -> Dict[str, Any]:
        """
        Search for flights using Google Flights.
        
        Searches for flight options between airports with pricing and schedule information.
        
        Args:
            departure_id: Departure airport ID (e.g., "LAX", "JFK")
            arrival_id: Arrival airport ID (e.g., "LAX", "JFK")
            outbound_date: Departure date (YYYY-MM-DD)
            return_date: Return date (YYYY-MM-DD) for round-trip flights
            currency: Currency code for price display
            search_locale: Search locale for results
        """
        # Build flight search query
        query = f"flights from {departure_id} to {arrival_id} on {outbound_date}"
        if return_date:
            query += f" returning {return_date}"
        
        # Build flight-specific additional parameters
        additional_params = {
            'departure_id': departure_id,
            'arrival_id': arrival_id,
            'outbound_date': outbound_date,
            'return_date': return_date,
            'currency': currency,
            'search_locale': search_locale
        }
        
        # Filter out None values
        additional_params = {k: v for k, v in additional_params.items() if v is not None}
        
        # Build kwargs for internal processing
        kwargs = {
            'query': query,
            'search_type': 'flights',
            'engine': 'google_serp',  # Only Google supports flights
            'max_results': 20,
            'additional_params': additional_params
        }
        
        params = self._build_search_parameters(kwargs)
        engine = self.registry.get_engine('google_serp')
        
        if not engine:
            return {
                'success': False,
                'error': 'Google SERP engine not available',
                'message': 'Flight search requires Google SERP API configuration'
            }
        
        try:
            response = engine.execute_search(params)
            return response.to_dict()
        except Exception as e:
            error_response = self.error_handler.handle_search_error(e, query)
            return error_response
    
    @agentc_tool()
    async def events_search(
        self,
        query: str,
        location: Optional[str] = None,
        max_results: int = 10
    ) -> Dict[str, Any]:
        """
        Search for events using Google Events.
        
        Finds local and online events based on query and location.
        
        Args:
            query: The event search query to perform
            location: Location to search for events
            max_results: Maximum number of events to return (1-50)
        """
        # Build kwargs for internal processing
        kwargs = {
            'query': query,
            'search_type': 'events',
            'engine': 'google_serp',  # Only Google supports events
            'max_results': max_results
        }
        
        # Add event-specific additional parameters
        if location:
            kwargs['additional_params'] = {'location': location}
        
        params = self._build_search_parameters(kwargs)
        engine = self.registry.get_engine('google_serp')
        
        if not engine:
            return {
                'success': False,
                'error': 'Google SERP engine not available',
                'message': 'Event search requires Google SERP API configuration'
            }
        
        try:
            response = engine.execute_search(params)
            return response.to_dict()
        except Exception as e:
            error_response = self.error_handler.handle_search_error(e, query)
            return error_response
    
    @agentc_tool()
    async def get_engine_info(
        self,
        engine_name: Optional[str] = None,
        include_setup_instructions: bool = True
    ) -> Dict[str, Any]:
        """
        Get information about available search engines and their capabilities.
        
        Provides detailed configuration status, capabilities, and setup instructions
        for search engines.
        
        Args:
            engine_name: Specific engine to get info about. If not provided, returns info for all engines
            include_setup_instructions: Include setup instructions for missing configurations
        """
        try:
            if engine_name:
                # Get info for specific engine
                engine = self.registry.get_engine(engine_name)
                if not engine:
                    # Check if it's a known engine that's not configured
                    config_status = self.config_manager.get_configuration_status()
                    if engine_name in config_status.engine_configs:
                        engine_config = config_status.engine_configs[engine_name]
                        info = {
                            'engine_name': engine_name,
                            'available': False,
                            'configuration_status': engine_config.to_dict(),
                            'error': f'Engine {engine_name} not available - configuration required'
                        }
                        if include_setup_instructions and engine_config.configuration_hints:
                            info['setup_instructions'] = engine_config.configuration_hints
                        return info
                    else:
                        return {'error': f'Engine {engine_name} not found'}
                
                health_status = engine.get_health_status()
                supported_params = engine.get_supported_parameters()
                
                info = {
                    'engine_name': engine_name,
                    'available': True,
                    'health_status': health_status.to_dict(),
                    'supported_parameters': supported_params,
                    'capabilities': {
                        'search_types': [st.value for st in engine.capabilities.search_types],
                        'supports_pagination': engine.capabilities.supports_pagination,
                        'supports_date_filtering': engine.capabilities.supports_date_filtering,
                        'supports_domain_filtering': engine.capabilities.supports_domain_filtering,
                        'supports_safe_search': engine.capabilities.supports_safe_search,
                        'max_results_per_request': engine.capabilities.max_results_per_request
                    }
                }
            else:
                # Get comprehensive info for all engines
                config_status = self.config_manager.get_configuration_status()
                all_engines = self.registry.get_available_engines()
                health_status = self.registry.get_health_status_all()
                
                info = {
                    'configuration_summary': config_status.to_dict(),
                    'available_engines': all_engines,
                    'healthy_engines': self.registry.get_healthy_engines(),
                    'configured_engines': self.registry.get_engines_with_api_keys(),
                    'health_status': {name: status.to_dict() for name, status in health_status.items()},
                    'registry_stats': self.registry.get_registry_stats()
                }
                
                # Add setup instructions for missing configurations
                if include_setup_instructions and config_status.missing_api_keys:
                    missing_configs = self.config_manager.get_missing_configurations()
                    setup_instructions = {}
                    for engine_name, api_key_name, instructions in missing_configs:
                        setup_instructions[engine_name] = {
                            'api_key_name': api_key_name,
                            'instructions': instructions
                        }
                    info['setup_instructions'] = setup_instructions
                
                # Add configuration summary text
                info['configuration_summary_text'] = self.config_manager.get_configuration_summary()
            
            return info
            
        except Exception as e:
            logger.error(f"Error getting engine info: {e}")
            return {
                'error': str(e),
                'suggestion': 'Check your environment variables and API key configuration'
            }
    
    def _build_search_parameters(self, kwargs: Dict[str, Any]) -> SearchParameters:
        """
        Build and validate SearchParameters from kwargs.
        
        Args:
            kwargs: Raw parameters from tool call
            
        Returns:
            Validated SearchParameters object
        """
        # Parse dates if provided
        start_date = None
        end_date = None
        
        if kwargs.get('start_date'):
            start_date = datetime.strptime(kwargs['start_date'], '%Y-%m-%d')
        if kwargs.get('end_date'):
            end_date = datetime.strptime(kwargs['end_date'], '%Y-%m-%d')
        
        # Build parameters
        params = SearchParameters(
            query=kwargs.get('query', ''),
            engine=kwargs.get('engine', 'auto'),
            search_type=SearchType(kwargs.get('search_type', 'web')),
            max_results=kwargs.get('max_results', 10),
            safesearch=SafeSearchLevel(kwargs.get('safesearch', 'moderate')),
            language=kwargs.get('language', 'en'),
            region=kwargs.get('region', 'us'),
            include_images=kwargs.get('include_images', False),
            include_domains=kwargs.get('include_domains'),
            exclude_domains=kwargs.get('exclude_domains'),
            search_depth=SearchDepth(kwargs.get('search_depth', 'standard')),
            start_date=start_date,
            end_date=end_date,
            page=kwargs.get('page', 1),
            additional_params=kwargs.get('additional_params', {})
        )
        
        # Validate parameters
        validation_result = self.validator.validate_parameters(params)
        if not validation_result.is_valid:
            raise ValueError(f"Parameter validation failed: {validation_result.errors}")
        
        return params
