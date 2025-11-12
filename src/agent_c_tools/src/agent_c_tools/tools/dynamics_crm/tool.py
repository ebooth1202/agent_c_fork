import yaml
import json
import re
import datetime

from typing import Optional, TYPE_CHECKING, Dict, List, Literal, Any
from agent_c.tools import Toolset
from agent_c.tools.tool_source import  ToolSource
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.util.markdown_utils import as_markdown
from agent_c.util.uncish_path import UNCishPath
from .query_config import QueryConfig
from .error_handler import format_invalid_odata_error, format_lookup_not_found_error,  format_multiple_matches_error, format_api_error, format_excel_creation_error

if TYPE_CHECKING:
    from agent_c.models.context.interaction_context import InteractionContext

class DynamicsCrmTools(Toolset):
    """
    Microsoft Dynamics 365 CRM integration toolset.
    
    This toolset provides comprehensive integration with Microsoft Dynamics 365 CRM, enabling
    agents to query, analyze, and create CRM data. It supports standard and custom entities,
    with optimized field selection to reduce token usage.
    
    Available Methods:
        - get_entities: Retrieve one or more entities (accounts, leads, opportunities, contacts, etc.)
        - force_login: Force re-authentication with Dynamics 365
        - dynamics_user_id: Get the Dynamics user ID for the authenticated user
        - create_entity: Create new entities (notes, appointments, tasks, phone calls)
    
    Key Features:
        - Support for standard entities (accounts, leads, opportunities, contacts, etc.)
        - Support for custom entities (service offerings, industry verticals, business units)
        - OData query support for advanced filtering
        - Automatic HTML/XML content cleaning for notes and emails
        - Large dataset handling with automatic Excel file export
        - Token-optimized field selection with override options
        - Batch entity detail retrieval
    
    Requirements:
        - DYNAMICS_ENDPOINT, DYNAMICS_CLIENT_ID, DYNAMICS_SCOPE environment variables
        - REDIRECT_URI, TOKEN_ENDPOINT for OAuth authentication
        - CENTRIC_ID, CENTRIC_PW for user credentials
        - WorkspaceTools (for large dataset file operations)
    
    Usage Notes:
        - Only active entities (statecode eq 0) are returned by default for accounts
        - Large responses (>25,000 tokens or >5 records) are automatically saved to Excel
        - Results include relationship data through $expand queries
        - Custom entities include service offerings, industry verticals, and business units
    """
    name = 'dynamics_crm'
    needed_keys = ['DYNAMICS_ENDPOINT', 'DYNAMICS_CLIENT_ID', 'DYNAMICS_SCOPE',
                   'DYNAMICS_REDIRECT_URI', 'DYNAMICS_TOKEN_ENDPOINT', 'DYNAMICS_USER_ID', 'DYNAMICS_PASSWORD']

    ENTITY_CLEAN_FIELDS = {
        'annotations': ('notetext', 'html.parser'),
        'posts': ('text', 'xml'),
        'emails': ('description', 'html.parser'),
        'phonecalls': ('description', 'html.parser'),
        'appointments': ('description', 'html.parser')
    }

    def _create_client(self, context: 'InteractionContext') -> 'DynamicsAPI':
        """Create Dynamics API client instance."""
        from agent_c_tools.tools.dynamics_crm.util.dynamics_api import DynamicsAPI

        if not context.env_loader.validate_keys(self.needed_keys):
            self.valid = False
            self.logger.error("Missing required Dynamics CRM environment keys.")
            context.notifier.send_tool_error(self.name, f"Missing required Dynamics CRM environment keys!\n{as_markdown(self.needed_keys)}")
            return None

        self.base_url: str = context.env_loader.get_env('DYNAMICS_ENDPOINT')
        self.client_id: str = context.env_loader.get_env('DYNAMICS_CLIENT_ID')
        self.dynamics_scope: str = context.env_loader.get_env('DYNAMICS_SCOPE')
        self.redirect_uri: str = context.env_loader.get_env('DYNAMICS_REDIRECT_URI')
        self.token_endpoint: str = context.env_loader.get_env('DYNAMICS_TOKEN_ENDPOINT')
        self.access_token: str = context.env_loader.get_env('DYNAMICS_ACCESS_TOKEN', '')
        self.user_id: str = context.env_loader.get_env('DYNAMICS_USER_ID')
        self.user_pw: str = context.env_loader.get_env('DYNAMICS_PASSWORD')


        # Workspace tool is accessed directly via tool_chest when needed
        # Main Dynamics API object to work with
        dynamics_object = DynamicsAPI(base_url=self.base_url, client_id=self.client_id,
                                           dynamics_scope=self.dynamics_scope, redirect_uri=self.redirect_uri,
                                           token_endpoint=self.token_endpoint, access_token=self.access_token,
                                           user_id=self.user_id, user_pw=self.user_pw)
        return dynamics_object

    def _client(self, context: 'InteractionContext') -> 'DynamicsAPI':
        """Get or create Dynamics API client instance."""
        cache = context.chat_user.tool_cache(self)
        if 'dynamics_object' not in cache:
            cache['dynamics_object'] = self._create_client(context)
        return cache['dynamics_object']

    @staticmethod
    def clean_html_xml(text, parser='html.parser'):
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(text, parser)
        if parser == 'xml':
            return ''.join(soup.findAll(text=True))
        else:
            return soup.get_text()
    
    @staticmethod
    def _is_guid(value: str) -> bool:
        """
        Check if a string matches GUID pattern.
        
        Args:
            value: String to check
            
        Returns:
            True if value matches GUID pattern
        """
        guid_pattern = re.compile(
            r'^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$'
        )
        return bool(guid_pattern.match(value))
    
    def _resolve_lookup_filter(self, value: str, lookup_entity: str) -> str:
        """
        Convert name to GUID using cached lookups.
        
        If value is already a GUID, return it unchanged.
        If value is a name, look it up in common_lookups cache.
        
        Args:
            value: Name or GUID to resolve
            lookup_entity: Entity type to look in (e.g., 'businessunits')
            
        Returns:
            GUID string
            
        Raises:
            ValueError: If no match found or multiple matches (with formatted error)
        """
        # If already a GUID, return it
        if self._is_guid(value):
            return value
        
        # Look up in common_lookups
        lookups = self.dynamics_object.common_lookups.get(lookup_entity, {})
        if not lookups:
            available = list(self.dynamics_object.common_lookups.keys())
            raise ValueError(
                format_lookup_not_found_error(lookup_entity, value, available)
            )
        
        # Case-insensitive partial matching
        value_lower = value.lower()
        matches = []
        
        for guid, name in lookups.items():
            if value_lower in name.lower():
                matches.append((guid, name))
        
        # Handle match results
        if len(matches) == 0:
            available_options = list(lookups.values())
            raise ValueError(
                format_lookup_not_found_error(lookup_entity, value, available_options)
            )
        elif len(matches) > 1:
            # Check for exact match
            exact_matches = [(g, n) for g, n in matches if n.lower() == value_lower]
            if len(exact_matches) == 1:
                return exact_matches[0][0]
            
            match_names = [n for _, n in matches]
            raise ValueError(
                format_multiple_matches_error(lookup_entity, value, match_names)
            )
        
        return matches[0][0]
    
    def _build_named_filters(self, config: QueryConfig) -> Optional[str]:
        """
        Build OData filter strings from named filter parameters.
        
        Args:
            config: Query configuration with named filter fields
            
        Returns:
            OData filter string or None if no named filters
        """
        filter_parts = []
        
        # Service offering filter (checks 3 fields)
        if config.filter_by_service_offering:
            so_guids = []
            for so_name in config.filter_by_service_offering:
                try:
                    guid = self._resolve_lookup_filter(so_name, 'serviceofferings')
                    so_guids.append(guid)
                except ValueError as e:
                    self.logger.warning(f"Service offering lookup failed: {e}")
                    raise
            
            # Build filter for all 3 service offering fields
            so_conditions = []
            for guid in so_guids:
                so_conditions.extend([
                    f"_cen_serviceofferingcapabiity1_value eq '{guid}'",
                    f"_cen_serviceofferingcapability2_value eq '{guid}'",
                    f"_cen_serviceofferingcapability3_value eq '{guid}'"
                ])
            filter_parts.append(f"({' or '.join(so_conditions)})")
        
        # Business unit filter
        if config.filter_by_business_unit:
            bu_conditions = []
            for bu_name in config.filter_by_business_unit:
                try:
                    guid = self._resolve_lookup_filter(bu_name, 'businessunits')
                    bu_conditions.append(f"_owningbusinessunit_value eq '{guid}'")
                except ValueError as e:
                    self.logger.warning(f"Business unit lookup failed: {e}")
                    raise
            filter_parts.append(f"({' or '.join(bu_conditions)})")
        
        # Industry vertical filter
        if config.filter_by_industry_vertical:
            iv_conditions = []
            for iv_name in config.filter_by_industry_vertical:
                try:
                    guid = self._resolve_lookup_filter(iv_name, 'industryverticals')
                    iv_conditions.append(f"_cen_centricindustryvertical_value eq '{guid}'")
                except ValueError as e:
                    self.logger.warning(f"Industry vertical lookup failed: {e}")
                    raise
            filter_parts.append(f"({' or '.join(iv_conditions)})")
        
        if not filter_parts:
            return None
        
        # Combine all filter parts with 'and'
        return ' and '.join(filter_parts)

    def _build_query_config(self, **kwargs) -> QueryConfig:
        """
        Build and validate query configuration from kwargs.
        
        Args:
            **kwargs: Raw parameters from tool invocation
            
        Returns:
            QueryConfig: Validated configuration object
        """
        config = QueryConfig(
            entity_type=kwargs.get('entity_type', 'opportunities'),
            entity_id=kwargs.get('entity_id', None),
            query_params=kwargs.get('query_params', ''),
            limit=kwargs.get('limit', 10),
            additional_fields=kwargs.get('additional_fields', None),
            override_fields=kwargs.get('override_fields', None),
            additional_expand=kwargs.get('additional_expand', None),
            workspace_name=kwargs.get('workspace_name', 'project'),
            file_path=kwargs.get('file_path', '').strip(),
            force_save=kwargs.get('force_save', False),
            filter_by_service_offering=kwargs.get('filter_by_service_offering', None),
            filter_by_business_unit=kwargs.get('filter_by_business_unit', None),
            filter_by_industry_vertical=kwargs.get('filter_by_industry_vertical', None)
        )
        
        # Build named filters if any are specified
        named_filter = self._build_named_filters(config)
        
        # Integrate named filters into query_params
        if named_filter:
            if "$filter" in config.query_params:
                # Extract existing filter
                filter_match = re.search(r'\$filter=([^&]*)', config.query_params)
                if filter_match:
                    existing_filter = filter_match.group(1)
                    # Combine with named filter
                    combined_filter = f"({existing_filter}) and ({named_filter})"
                    config.query_params = config.query_params.replace(
                        filter_match.group(0), f"$filter={combined_filter}"
                    )
            else:
                # Add named filter as new $filter
                separator = "&" if config.query_params else ""
                config.query_params += f"{separator}$filter={named_filter}"
        
        # Handle statecode filter for accounts
        if config.entity_type == 'accounts':
            if "$filter" in config.query_params:
                filter_part = re.search(r'\$filter=([^&]*)', config.query_params)
                if filter_part:
                    filter_content = filter_part.group(1)
                    if 'statecode' not in filter_content:
                        statecode_filter = "statecode eq 0"
                        new_filter = f"({statecode_filter}) and ({filter_content})"
                        config.query_params = config.query_params.replace(
                            filter_part.group(0), f"$filter={new_filter}"
                        )
        
        # Add $top if not present and limit is specified
        if "$top" not in config.query_params and config.limit > 0:
            config.query_params += f"&$top={config.limit}"
        
        return config

    async def _fetch_entities(self, config: QueryConfig):
        """
        Fetch entities from Dynamics API based on configuration.
        
        Args:
            config: Query configuration
            
        Returns:
            List of entity dictionaries or None
            
        Raises:
            InvalidODataQueryError: If the OData query is malformed
            Exception: For other API errors
        """
        # Ensure common lookups are loaded
        if self.dynamics_object.common_lookups is None:
            await self.dynamics_object.one_time_lookups()
        
        # Fetch entities based on whether we have a specific ID or not
        if config.entity_id:
            return await self.dynamics_object.get_entities(
                entity_type=config.entity_type,
                entity_id=config.entity_id,
                additional_fields=config.additional_fields,
                override_fields=config.override_fields,
                additional_expand=config.additional_expand
            )
        else:
            return await self.dynamics_object.get_entities(
                entity_type=config.entity_type,
                query_params=config.query_params,
                additional_fields=config.additional_fields,
                override_fields=config.override_fields,
                additional_expand=config.additional_expand
            )

    def _clean_entity_data(self, entities, entity_type: str):
        """
        Clean HTML/XML content from entity fields.
        
        Args:
            entities: List of entity dictionaries or single entity
            entity_type: Type of entities being cleaned
            
        Returns:
            Cleaned entities (same structure as input)
        """
        if entities is None or entity_type not in self.ENTITY_CLEAN_FIELDS:
            return entities
        
        field, parser = self.ENTITY_CLEAN_FIELDS[entity_type]
        
        # Handle both single entity and list of entities
        entities_list = entities if isinstance(entities, list) else [entities]
        
        for entity in entities_list:
            if field in entity:
                entity[field] = self.clean_html_xml(entity[field], parser)
        
        return entities

    async def _present_results(self, context: 'InteractionContext', entities, config: QueryConfig) -> str:
        """
        Present query results to the user using DataPresenter.
        
        Delegates to DataPresenter for smart presentation mode selection.
        Handles file saving for large datasets.
        
        Args:
            entities: List of entity dictionaries
            config: Query configuration
            **kwargs: Additional context (tool_context, etc.)
            
        Returns:
            YAML string containing results or file information
        """
        from .data_presenter import DataPresenter

        # Create presenter
        presenter = DataPresenter(agent_runtime=context.agent_runtime)
        
        # Get presentation with automatic mode selection
        presentation = presenter.present(entities=entities, entity_type=config.entity_type, mode='auto')
        
        # Check if we need to save to file (> 15 records)
        should_save = (
            config.force_save or 
            len(entities) > 15 or
            presentation['estimated_tokens'] > 25000
        )
        
        if should_save:
            # Save to file but still return summary/data
            file_info = await self._save_to_file(context, entities, config, presentation)
            # Add file save notification to presentation
            presentation['file_saved'] = True
            presentation['file_unc_path'] = file_info['unc_path']
            presentation['note'] = presentation.get('note', '') + f' Full dataset saved to Excel file at {file_info["unc_path"]}.'
        
        # Return YAML format (with summary or full data, plus file notification if saved)
        return yaml.dump(presentation, default_flow_style=False, sort_keys=False, allow_unicode=True)
    
    async def _save_to_file( self, context: 'InteractionContext', entities: List,
                             config: QueryConfig, presentation: Dict) -> Dict:
        """
        Save entities to Excel file and send notification.
        
        Args:
            entities: List of entity dictionaries
            config: Query configuration
            presentation: Presentation dictionary from DataPresenter
            tool_context: Tool context with bridge and runtime
            
        Returns:
            Dictionary with file_name, unc_path, workspace_name
        """
        self.logger.info(
            f"Saving large dataset: force_save={config.force_save}, "
            f"tokens={presentation['estimated_tokens']}, records={len(entities)}"
        )
        
        # Create file name
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        file_name = f'{config.entity_type}_{timestamp}.xlsx'
        
        # Construct UNC path
        unc_path = self._build_unc_path(config.workspace_name, config.file_path, file_name)
        
        # Create Excel file
        try:
            from agent_c_tools.helpers.dataframe_in_memory import create_excel_in_memory
            import pandas as pd
            excel_buffer = create_excel_in_memory(pd.DataFrame(entities))
        except Exception as e:
            return format_excel_creation_error(str(e))


        workspace = context.chat_user.workspaces.get(config.workspace_name, None)
        if workspace is None:
            error_msg = f"Workspace '{config.workspace_name}' not found for saving file."
            await context.notifier.send_tool_error(self.name, error_msg)
            self.logger.error(error_msg)
            return {'error': error_msg}

        # Write file
        await workspace.write_bytes(path=unc_path, mode='write', data=excel_buffer.getvalue())
        self.logger.info(f'Saved to {config.workspace_name}: {file_name}')
        
        # Get file system path
        file_system_path = self._get_file_system_path(context, unc_path)
        display_path = file_system_path if file_system_path else unc_path
        file_url = self._create_file_url(file_system_path, unc_path)
        
        # Send markdown notification
        await self._send_file_notification(context, file_name, display_path, file_url, len(entities),
                                           presentation['estimated_tokens'], config.file_path)
        
        # Return file info for agent to use later
        return {
            'file_name': file_name,
            'unc_path': unc_path,
            'workspace_name': config.workspace_name,
            'file_path': config.file_path if config.file_path else None
        }
    
    def _build_unc_path(self, workspace_name: str, file_path: str, file_name: str) -> str:
        """Construct UNC path from components."""
        if file_path:
            return f"//{workspace_name}/{file_path}/{file_name}"
        else:
            return f"//{workspace_name}/{file_name}"
    
    def _get_file_system_path(self, context: 'InteractionContext',  unc_path: str) -> Optional[str]:
        """Get OS file system path from UNC path."""
        path = UNCishPath(unc_path)
        if path.source in context.chat_user.workspaces:
            return context.chat_session.user.workspaces[path.source].full_path(path.path, mkdirs=False)
        return None

    def _create_file_url(self, file_system_path: Optional[str], unc_path: str) -> str:
        """Create file:// URL from paths."""
        if file_system_path:
            url_path = file_system_path.replace('\\', '/')
            return f"file://{url_path}" if url_path.startswith('/') else f"file:///{url_path}"
        else:
            return f"file:///{unc_path.replace('//', '').replace('\\', '/')}"
    
    async def _send_file_notification(
        self, context: 'InteractionContext', file_name: str, display_path: str,
        file_url: str, record_count: int, token_count: int, file_path: str
    ):
        """Send markdown notification about saved file."""
        markdown_message = f""":::IMPORTANT
📁 **File Saved Successfully**

**File:** `{file_name}`  
**Location:** [{display_path}]({file_url})  
**Contents:** {record_count} records saved  
**Token Size:** {token_count:,} tokens

⚠️ **Browser Security Notice:**  
Due to browser security restrictions, you may need to manually navigate to the file location to open it.

**Path to copy:** `{display_path}`
:::"""
        
        await context.render_media_markdown(markdown_message, self.__class__.__name__)

    @agentc_tool()
    async def get_entities(
            self,
            context: 'InteractionContext',
            entity_type: Literal[
                'accounts', 'leads', 'opportunities', 'contacts', 'annotations',
                'appointments', 'tasks', 'emails', 'posts', 'phonecalls',
                'cen_serviceofferingcapabilitieses', 'businessunits',
                'cen_industryverticalsubs', 'cen_industryverticals'
            ] = 'opportunities',
            entity_id: Optional[str] = None,
            query_params: Optional[str] = None,
            limit: int = 0,
            workspace_name: str = 'project',
            force_save: bool = False,
            file_path: str = '',
            additional_fields: Optional[List[str]] = None,
            additional_expand: Optional[Dict[str, List[str]]] = None,
            override_fields: Optional[List[str]] = None,
            filter_by_service_offering: Optional[List[str]] = None,
            filter_by_business_unit: Optional[List[str]] = None,
            filter_by_industry_vertical: Optional[List[str]] = None
    ):
        """
        Get one or more entities from Dynamics CRM.

        Entities include 'accounts', 'leads', 'opportunities', 'contacts', 'annotations', 'appointments',
        'tasks', 'emails', 'posts', 'phonecalls'.

        This enables you to retrieve data and analyze it from a CRM system. All query_params must be
        Dynamics compatible odata queries or they will not work.

        Custom entities in this instance:
        - cen_serviceofferingcapabilitieses: Service offering names like Data & Analytics, Modern Software Delivery
        - cen_industryverticalsubs: Sub-categories of service offerings like Software Quality Assurance and Testing, Agile
        - businessunits: Geographic city office locations like Boston, Columbus, Chicago
        - cen_industryverticals: Industry verticals like Healthcare, Financial Services, Retail
        - cen_airelated: Option set field to denote if an entity is AI related or not

        The function is optimized to return only necessary fields by default to improve efficiency and reduce token usage.

        Args:
            entity_type: The type of Dynamics entity to retrieve. Common values are "accounts", "leads", "opportunities"
            entity_id: The unique ID assigned by Dynamics to the entity record
            query_params: Dynamics compatible query to filter the entity list. Include $filter= when your query is a filter
            limit: The maximum number of entities to return. '0' means return all records. Default is all records
            workspace_name: Workspace name to use for saving files
            force_save: If user specifically requests the data be saved to a file
            file_path: Path within the workspace to save the file (e.g., "reports/dynamics")
            additional_fields: Optional additional fields to include in the response beyond the default fields
            additional_expand: Optional additional expand relationships to include in the response. Dictionary with keys representing relationship names and values are arrays of fields to expand
            override_fields: List of specific fields to return for the entity. This will override the default fields returned. Do not use unless you absolutely must
            filter_by_service_offering: Filter by service offering name(s) or GUID(s). Examples: ["Data & Analytics", "Cybersecurity"]. Accepts friendly names or GUIDs
            filter_by_business_unit: Filter by business unit name(s) or GUID(s). Examples: ["Columbus", "Chicago"]. Accepts friendly names or GUIDs
            filter_by_industry_vertical: Filter by industry vertical name(s) or GUID(s). Examples: ["Healthcare", "Financial Services"]. Accepts friendly names or GUIDs
        """
        # Handle default limit with user notification
        if limit > 0:
            message = (
                ":::NOTE\n"
                f"Limit parameter was provided, only returning {limit} records.\n"
                "Please ask for a specific number of records you want if you need fewer. "
                "Asking for 0 records returns all records."
                ":::"
            )
            await context.render_media_markdown(message, self.__class__.__name__)

        # Step 1: Build and validate query configuration
        config = self._build_query_config(
            entity_type=entity_type,
            entity_id=entity_id,
            query_params=query_params,
            limit=limit,
            workspace_name=workspace_name,
            force_save=force_save,
            file_path=file_path,
            additional_fields=additional_fields,
            additional_expand=additional_expand,
            override_fields=override_fields,
            filter_by_service_offering=filter_by_service_offering,
            filter_by_business_unit=filter_by_business_unit,
            filter_by_industry_vertical=filter_by_industry_vertical
        )
        
        # Step 2: Fetch entities from Dynamics API
        from .util.dynamics_api import InvalidODataQueryError
        try:
            entities = await self._fetch_entities(config)
        except InvalidODataQueryError as e:
            return format_invalid_odata_error(config.query_params, str(e))
        except ValueError as e:
            # ValueError is raised by lookup resolution with formatted errors
            return str(e)
        except Exception as e:
            return format_api_error('fetching entities', str(e))
        
        # Step 3: Clean HTML/XML content from entity data
        entities = self._clean_entity_data(entities, config.entity_type)
        
        # Step 4: Present results to user (handles formatting and file saving)
        return await self._present_results(context, entities, config)

    @agentc_tool()
    async def force_login(self, context: 'InteractionContext'):
        """force re-login on dynamics"""
        try:
            dynamics_object = self._client(context)
            dynamics_object.access_token = None
            await dynamics_object.authorize_dynamics()
        except Exception as e:
            self.logger.error(f"Error fetching WhoAmI data: {str(e)}")
            raise e

    @agentc_tool()
    async def dynamics_user_id(self, context: 'InteractionContext'):
        """Get the whoami Dyanmics ID, if not available, re-authorize"""
        dynamics_object = self._client(context)
        if dynamics_object.whoami_id is None:
            await dynamics_object.authorize_dynamics()

        if dynamics_object.common_lookups is None:
            await dynamics_object.one_time_lookups()

        return json.dumps({'whoami_id': f'{dynamics_object.whoami_id}'})



    @agentc_tool()
    async def create_entity(self, context: 'InteractionContext',
                            entity_data: Dict[str, Any],
                            entity_type: Literal['annotations', 'appointments', 'tasks', 'phonecalls'] = 'tasks' ) -> str:
        """
        Create a new entity in Dynamics CRM.

        Only select entity types are allowed for creation to maintain data integrity.

        Args:
            entity_type: The type of entity to create. Must be one of: 'annotations', 'appointments', 'tasks', 'phonecalls'
            entity_data: A dictionary containing the data for the new entity
        """
        if entity_data is None or entity_type is None:
            return json.dumps({"error": "Missing required parameters: entity_type, entity_data"})

        if entity_type not in ['annotations', 'appointments', 'tasks', 'phonecalls']:
            return json.dumps({"error": "Only allowing select entities to be created. "
                                        "Must be one of: 'annotations', 'appointments', 'tasks', 'phonecalls'"})



        new_entity = await self._client(context).create_entity(entity_type, entity_data)

        if new_entity:
            return json.dumps(new_entity)
        else:
            return json.dumps({"error": "Failed to create entity"})

