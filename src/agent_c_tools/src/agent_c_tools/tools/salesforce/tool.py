"""Salesforce CRM integration toolset."""
import logging
from typing import Optional, Dict, Any, TYPE_CHECKING, cast
from collections import OrderedDict
from datetime import datetime, date

import pandas as pd

from agent_c.tools import Toolset, agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

if TYPE_CHECKING:
    from simple_salesforce import Salesforce
    from agent_c.models.interaction_context import InteractionContext
    from agent_c_tools.tools.workspace import WorkspaceTools


class SalesforceTools(Toolset):
    """
    Salesforce CRM integration toolset.
    
    This toolset provides full integration with Salesforce CRM, enabling agents to query data,
    create records, update existing records, and delete records using SOQL (Salesforce Object Query Language).
    
    Requirements:
        - SALESFORCE_USERID: Salesforce username
        - SALESFORCE_PASSWORD: Salesforce password
        - SALESFORCE_SECURITY_TOKEN: Salesforce security token
        - SALESFORCE_DOMAIN: (Optional) Custom Salesforce domain
    """
    
    name = 'salesforce'
    provider = 'salesforce'
    
    dependencies = [
        DependencySpec(package="simple-salesforce", import_name="simple_salesforce", spec=">=1.12,<2"),
        DependencySpec(package="pandas", spec=">=2.0,<3"),
    ]
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.logger: logging.Logger = logging.getLogger(__name__)

    def _get_salesforce_client(self, context: 'InteractionContext') -> 'Salesforce':
        """Initialize and return a Salesforce client using environment variables."""
        try:
            from simple_salesforce import Salesforce
        except ImportError:
            context.notifier.send_tool_error(
                "salesforce",
                "Missing dependency: simple-salesforce. Please install it with: pip install simple-salesforce>=1.12"
            )
            raise
            
        username = context.chat_user.get_env('SALESFORCE_USERID')
        password = context.chat_user.get_env('SALESFORCE_PASSWORD')
        security_token = context.chat_user.get_env('SALESFORCE_SECURITY_TOKEN')
        
        if not all([username, password, security_token]):
            missing = []
            if not username:
                missing.append('SALESFORCE_USERID')
            if not password:
                missing.append('SALESFORCE_PASSWORD')
            if not security_token:
                missing.append('SALESFORCE_SECURITY_TOKEN')
            raise ValueError(f"Missing required Salesforce credentials: {', '.join(missing)}")
        
        return Salesforce(
            username=username,
            password=password,
            security_token=security_token
        )

    @staticmethod
    def _convert_dates_to_iso_format(record: Dict[str, Any]) -> Dict[str, Any]:
        """Convert datetime and date objects to ISO format strings."""
        for key, value in record.items():
            if isinstance(value, (datetime, date)):
                record[key] = value.isoformat()
        return record

    @staticmethod
    def _deduplicate_keys(data: Dict[str, Any]) -> Dict[str, Any]:
        """Remove duplicate keys from a dictionary."""
        deduplicated_data = OrderedDict()
        for key, value in data.items():
            deduplicated_data[key] = value
        return dict(deduplicated_data)

    @staticmethod
    def _clean_salesforce_record(record: dict) -> dict:
        """
        Clean a Salesforce record by removing Salesforce-specific metadata fields.
        """
        from .util import clean_salesforce_record
        return clean_salesforce_record(record)

    @agentc_tool()
    async def query_salesforce(
        self,
        context: 'InteractionContext',
        soql_query: str,
        workspace_name: Optional[str] = None,
        file_path: Optional[str] = None,
        force_save: bool = False
    ) -> str:
        """
        Query Salesforce data using SOQL (Salesforce Object Query Language).
        
        This tool executes SOQL queries and returns the results. Large result sets
        (>25,000 tokens) are automatically saved to an Excel file in the workspace.
        
        Args:
            soql_query: The SOQL query to execute (e.g., "SELECT Id, Name FROM Account WHERE Industry = 'Technology'")
            workspace_name: Workspace name to use for saving files (defaults to active workspace)
            file_path: Relative file path in the workspace for saving results (should have .xlsx extension)
            force_save: Set to True to save results to file regardless of size, useful for analysis
        """
        from .util import validate_soql_query, SalesforceQueryError
        from ...helpers.dataframe_in_memory import create_excel_in_memory
        from ...helpers.media_file_html_helper import get_file_html
        from ...helpers.path_helper import ensure_file_extension, create_unc_path, os_file_system_path
        
        self.logger.info(f"Querying Salesforce with SOQL: {soql_query}")
        
        try:
            # Get Salesforce client
            sf = self._get_salesforce_client(context)
            
            # Validate query
            if not validate_soql_query(soql_query):
                raise SalesforceQueryError("Invalid SOQL query")

            # Execute query
            results = sf.query_all(soql_query)

            if not results['records']:
                return "No records found"

            # Clean and process the records
            cleaned_records = [self._clean_salesforce_record(record) for record in results['records']]
            cleaned_records = [self._convert_dates_to_iso_format(record) for record in cleaned_records]

            # Convert to DataFrame
            df = pd.DataFrame(cleaned_records)
            
            # Get workspace tool
            workspace_tool = self.get_dependency_as('workspace', WorkspaceTools, context)
            if workspace_tool is None:
                return "Error: Workspace tools not available"

            # Count tokens in response
            response_size = self._count_tokens(df.to_json(), context)

            # Save to file if response is large or force_save is True
            if response_size > 25000 or force_save:
                # Set defaults
                if workspace_name is None:
                    workspace_name = context.chat_session.active_workspace
                if file_path is None:
                    file_path = f'salesforce_query_results_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
                
                file_path = ensure_file_extension(file_path, 'xlsx')
                unc_path = create_unc_path(workspace_name, file_path)

                # Create Excel in memory
                excel_buffer = create_excel_in_memory(df)

                # Write to workspace
                await workspace_tool.internal_write_bytes(
                    path=unc_path,
                    mode='write',
                    data=excel_buffer.getvalue()
                )
                
                # Get OS path for rendering
                os_path = os_file_system_path(workspace_tool, unc_path)

                # Render media to show file location
                await context.render_media(
                    content_type="text/html",
                    content=get_file_html(os_path, unc_path),
                    sent_by_class=self.__class__.__name__,
                    sent_by_function='query_salesforce'
                )

                # Return summary with preview
                preview = df.head(5).to_dict(orient='records')
                return {
                    'file_path': file_path,
                    'workspace_name': workspace_name,
                    'total_records': len(df),
                    'message': f"Query results saved to file {unc_path}",
                    'preview': preview
                }
            else:
                # Return data directly
                return df.to_dict(orient='records')

        except SalesforceQueryError as e:
            return f"Query error: {str(e)}"
        except Exception as e:
            self.logger.error(f"Error executing Salesforce query: {str(e)}")
            return f"Error executing Salesforce query: {str(e)}"

    @agentc_tool()
    async def create_record(
        self,
        context: 'InteractionContext',
        object_name: str,
        data: Dict[str, Any]
    ) -> str:
        """
        Create a new record in Salesforce.
        
        Use default Salesforce object names (e.g., 'Account', 'Contact', 'Opportunity').
        When associating records, use the related record's ID (e.g., AccountId for linking a Contact to an Account).
        You may need to query for existing records first to get their IDs.
        
        Args:
            object_name: The name of the Salesforce object (e.g., "Account", "Contact", "Opportunity")
            data: Dictionary containing the field values for the new record
        """
        self.logger.info(f"Creating {object_name} in Salesforce with: {data}")

        try:
            # Get Salesforce client
            sf = self._get_salesforce_client(context)
            
            # De-duplicate keys in the data dictionary
            clean_data = self._deduplicate_keys(data)

            # Create the record
            result = sf.__getattr__(object_name).create(clean_data)

            if result.get('success'):
                return {
                    "message": f"Successfully created {object_name} record",
                    "id": result['id']
                }
            else:
                errors = result.get('errors', [])
                return {
                    "error": "Failed to create record",
                    "details": errors
                }
                
        except Exception as e:
            self.logger.error(f"Error creating Salesforce record: {str(e)}")
            return f"Error creating Salesforce record: {str(e)}"

    @agentc_tool()
    async def update_record(
        self,
        context: 'InteractionContext',
        object_name: str,
        record_id: str,
        data: Dict[str, Any]
    ) -> str:
        """
        Update an existing record in Salesforce.
        
        Args:
            object_name: The name of the Salesforce object (e.g., "Account", "Contact")
            record_id: The ID of the record to update (Salesforce 15 or 18 character ID)
            data: Dictionary containing the updated field values
        """
        self.logger.info(f"Updating {object_name} with id {record_id} in Salesforce with: {data}")

        try:
            # Get Salesforce client
            sf = self._get_salesforce_client(context)
            
            # De-duplicate keys
            clean_data = self._deduplicate_keys(data)
            
            # Update the record
            result = sf.__getattr__(object_name).update(record_id, clean_data)
            
            return f"Successfully updated {object_name} record with ID {record_id}"
            
        except Exception as e:
            self.logger.error(f"Error updating Salesforce record: {str(e)}")
            return f"Error updating Salesforce record: {str(e)}"

    @agentc_tool()
    async def delete_record(
        self,
        context: 'InteractionContext',
        object_name: str,
        record_id: str
    ) -> str:
        """
        Delete a record from Salesforce.
        
        Warning: This action is permanent. Always verify the record before deletion.
        
        Args:
            object_name: The name of the Salesforce object (e.g., "Account", "Contact")
            record_id: The ID of the record to delete
        """
        self.logger.info(f"Deleting {object_name} with id {record_id} from Salesforce")

        try:
            # Get Salesforce client
            sf = self._get_salesforce_client(context)
            
            # Delete the record
            sf.__getattr__(object_name).delete(record_id)
            
            return f"Successfully deleted {object_name} record with ID {record_id}"
            
        except Exception as e:
            self.logger.error(f"Error deleting Salesforce record: {str(e)}")
            return f"Error deleting Salesforce record: {str(e)}"
