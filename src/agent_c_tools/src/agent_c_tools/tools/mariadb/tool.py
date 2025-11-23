from datetime import datetime
import os
import subprocess
import sys
import time
import json
import decimal
import logging
from typing import Dict, Any, List, Optional, Union, TYPE_CHECKING

from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from ...helpers.media_file_html_helper import get_file_html
from ...helpers.dataframe_in_memory import create_excel_in_memory
from ...helpers.path_helper import ensure_file_extension, create_unc_path, os_file_system_path

if TYPE_CHECKING:
    import mysql.connector
    import pandas as pd
    import sqlparse
    from sqlparse.sql import IdentifierList, Identifier, Function
    from sqlparse.tokens import Keyword, DML
    from agent_c.models.interaction_context import InteractionContext
    from ..workspace import WorkspaceTools


# Custom JSON encoder to handle Decimal types
class DecimalEncoder(json.JSONEncoder):
    """JSON encoder that handles Decimal types by converting them to float."""
    def default(self, obj):
        if isinstance(obj, decimal.Decimal):
            return float(obj)
        return super(DecimalEncoder, self).default(obj)


class MariaDBConnector:
    """
    Helper class for connecting to and querying a MariaDB database.
    This is the core database logic separated from the toolset interface.
    """
    # Configuration based on the HeidiSQL settings
    DEFAULT_CONFIG = {
        'host': '127.0.0.1',
        'port': 3306,
        'user': 'root',
        'password': '',  # Empty password as shown in the User Manager
        'database': 'auraroleplay'  # Default database
    }

    ALLOWED_FUNCTIONS = {
        'COUNT', 'SUM', 'AVG', 'MIN', 'MAX', 'GROUP_CONCAT',
        'TOTAL', 'AVG', 'COUNT', 'GROUP_CONCAT', 'MAX', 'MIN',
        'SUM', 'RANDOM', 'ABS', 'INSTR', 'LOWER', 'UPPER',
        'LENGTH', 'LTRIM', 'RTRIM', 'TRIM', 'REPLACE', 'ROUND',
        'TYPEOF'
    }

    def __init__(self, **kwargs):
        """
        Initialize the MariaDBConnector with connection parameters.
        Uses default settings if none provided.

        Args:
            **kwargs: Connection parameters to override defaults
        """
        # Override defaults with any provided kwargs
        self.config = self.DEFAULT_CONFIG.copy()
        self.config.update(kwargs)
        self.logger = logging.getLogger(__name__)


    def _validate_subqueries_and_functions(self, stmt):
        """
        Validate SQL subqueries and functions to prevent SQL injection.
        """
        for token in stmt.tokens:
            if isinstance(token, IdentifierList):
                for identifier in token.get_identifiers():
                    if isinstance(identifier, Function):
                        if identifier.get_name().upper() not in self.ALLOWED_FUNCTIONS:
                            return f"Unsupported function: {identifier.get_name()}"
            elif isinstance(token, Identifier):
                if isinstance(token.tokens[0], Function):
                    if token.tokens[0].get_name().upper() not in self.ALLOWED_FUNCTIONS:
                        return f"Unsupported function: {token.tokens[0].get_name()}"
            elif token.ttype is Keyword:
                if token.value.upper() == 'SELECT':
                    # This could be a subquery
                    subquery = token.parent
                    error = self._validate_subqueries_and_functions(subquery)
                    if error:
                        return error
        return None

    def _validate_sql_query(self, query: str) -> Union[str, None]:
        """
        Validate an SQL query to ensure it's safe to execute.
        Returns None if valid, or an error message if invalid.
        """
        # Parse the SQL query
        parsed = sqlparse.parse(query)
        if not parsed:
            return "Empty or invalid SQL query."

        # Get the first statement
        stmt = parsed[0]

        # Check if it's a SELECT statement
        if stmt.get_type() != 'SELECT':
            return "Only SELECT statements are allowed for read-only operations."

        # Check for potential SQL injection patterns
        lower_query = query.lower()
        if any(keyword in lower_query for keyword in 
               ['insert', 'update', 'delete', 'drop', 'truncate', 'alter']):
            return "Potential SQL injection detected. Query contains forbidden keywords."

        # Check for multiple statements
        if len(parsed) > 1:
            return "Multiple SQL statements are not allowed."

        # Validate subqueries and functions
        error = self._validate_subqueries_and_functions(stmt)
        if error:
            return error

        # If we've passed all checks, return None (indicating no issues)
        return None

    def connect(self):
        """
        Establish a connection to the MariaDB database.
        """
        try:
            conn_config = self.config.copy()
            conn_config['use_pure'] = True
            safe_config = {k: v for k, v in conn_config.items() if k != 'password'}
            self.logger.debug(f"Attempting connection with: {safe_config}")
            conn = mysql.connector.connect(**conn_config)
            return conn
        except mysql.connector.Error as e:
            error_msg = f"Error connecting to MariaDB: {e}"
            self.logger.error(error_msg)
            raise Exception(error_msg)
        except Exception as e:
            error_msg = f"Unexpected connection error: {e}"
            self.logger.error(error_msg)
            raise Exception(error_msg)

    async def execute_query(self, query: str):
        """
        Execute a read-only SQL query on the database.

        Args:
            query: SQL query to execute (SELECT statements only)

        Returns:
            Query results
        """
        try:
            # Validate the SQL query
            query = query.strip()
            if not query.lower().startswith('select'):
                return {"error": "Only SELECT queries are allowed for read-only operations."}

            validation_error = self._validate_sql_query(query)
            if validation_error:
                return {"error": validation_error}

            # Execute the query
            conn = self.connect()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(query)
            results = cursor.fetchall()
            cursor.close()
            conn.close()

            self.logger.debug(f"Query executed successfully. {len(results)} rows returned.")

            return results
        except Exception as e:
            error_msg = f"Error executing query: {str(e)}"
            self.logger.error(error_msg)
            return {"error": error_msg}

    async def get_tables(self) -> Dict[str, Any]:
        """
        Get a list of all tables in the database.

        Returns:
            Dictionary containing list of tables and status message
        """
        try:
            conn = self.connect()
            cursor = conn.cursor()
            cursor.execute("SHOW TABLES;")
            results = cursor.fetchall()
            cursor.close()
            conn.close()

            # Extract table names from results (SHOW TABLES returns a list of tuples)
            tables = [row[0] for row in results]

            return {
                "tables": tables,
                "message": f"Successfully retrieved {len(tables)} tables."
            }
        except Exception as e:
            error_msg = f"Error retrieving tables: {str(e)}"
            self.logger.error(error_msg)
            return {"error": error_msg}

    async def get_table_schema(self, table_name: str) -> Dict[str, Any]:
        """
        Get the schema details for a specific table.

        Args:
            table_name: Name of the table to get schema for

        Returns:
            Dictionary with table schema information
        """
        try:
            conn = self.connect()
            cursor = conn.cursor(dictionary=True)

            # Get table columns
            cursor.execute(f"DESCRIBE `{table_name}`;")
            columns = cursor.fetchall()

            # Get primary keys
            cursor.execute(f"""
                SELECT k.COLUMN_NAME
                FROM information_schema.table_constraints t
                JOIN information_schema.key_column_usage k
                USING(constraint_name,table_schema,table_name)
                WHERE t.constraint_type='PRIMARY KEY'
                AND t.table_schema=DATABASE()
                AND t.table_name='{table_name}';
            """)
            primary_keys = [row['COLUMN_NAME'] for row in cursor.fetchall()]

            cursor.close()
            conn.close()

            # Format the schema in a more readable way
            schema = [{
                "column_name": col['Field'],
                "data_type": col['Type'],
                "is_nullable": col['Null'] == 'YES',
                "is_primary_key": col['Field'] in primary_keys,
                "default": col['Default'],
                "extra": col['Extra']
            } for col in columns]

            return {
                "schema": schema,
                "message": f"Successfully retrieved schema for table '{table_name}'."
            }
        except Exception as e:
            error_msg = f"Error retrieving table schema: {str(e)}"
            self.logger.error(error_msg)
            return {"error": error_msg}

    async def get_database_info(self) -> Dict[str, Any]:
        """
        Get general information about the database server and connection.

        Returns:
            Dictionary with database server information
        """
        try:
            conn = self.connect()
            cursor = conn.cursor(dictionary=True)

            # Server version
            cursor.execute("SELECT VERSION() as version;")
            version = cursor.fetchone()['version']

            # Server variables
            cursor.execute("SHOW VARIABLES LIKE 'character_set_database';")
            charset = cursor.fetchone()['Value']

            cursor.execute("SHOW VARIABLES LIKE 'collation_database';")
            collation = cursor.fetchone()['Value']

            # Database size
            cursor.execute("""
                SELECT 
                    table_schema as 'database',
                    ROUND(SUM(data_length + index_length) / 1024 / 1024, 2) as 'size_mb'
                FROM information_schema.tables
                WHERE table_schema = DATABASE()
                GROUP BY table_schema;
            """)
            size_info = cursor.fetchone()

            cursor.close()
            conn.close()

            return {
                "database_name": self.config['database'],
                "server_version": version,
                "character_set": charset,
                "collation": collation,
                "size_mb": size_info['size_mb'] if size_info else None,
                "host": self.config['host'],
                "user": self.config['user'],
                "message": "Successfully retrieved database information."
            }
        except Exception as e:
            error_msg = f"Error retrieving database info: {str(e)}"
            self.logger.error(error_msg)
            return {"error": error_msg}

    def to_json(self, data):
        """
        Convert data to JSON string, handling Decimal types
        """
        return json.dumps(data, cls=DecimalEncoder, indent=2)

    @staticmethod
    def launch_heidi(heidi_path=None):
        """
        Attempt to launch HeidiSQL if it's not already running

        Args:
            heidi_path: Path to HeidiSQL executable. If None, tries common locations.
        """
        # Common paths where HeidiSQL might be installed
        common_paths = [
            r"C:\Program Files\HeidiSQL\heidisql.exe",
            r"C:\Program Files (x86)\HeidiSQL\heidisql.exe",
        ]

        if heidi_path:
            common_paths.insert(0, heidi_path)

        # Check if HeidiSQL is already running
        if sys.platform == 'win32':
            result = subprocess.run(["tasklist", "/FI", "IMAGENAME eq heidisql.exe"],
                                    capture_output=True, text=True)
            if "heidisql.exe" in result.stdout:
                print("HeidiSQL is already running.")
                return True

        # Try to launch HeidiSQL
        for path in common_paths:
            if os.path.exists(path):
                try:
                    subprocess.Popen([path])
                    print(f"Launched HeidiSQL from {path}")
                    # Give HeidiSQL time to start
                    time.sleep(2)
                    return True
                except Exception as e:
                    print(f"Error launching HeidiSQL: {e}")

        print("Could not find or launch HeidiSQL. Please launch it manually.")
        return False


class MariadbTools(Toolset):
    """
    Toolset for interacting with a MariaDB database.
    Provides tools for querying, exploring schema, and managing database connections.
    """
    
    name = "mariadb"
    provider = "mariadb"
    
    dependencies = [
        DependencySpec(package="mysql-connector-python", import_name="mysql.connector", spec=">=8.0,<9.0"),
        DependencySpec(package="pandas", spec=">=2.0,<3.0"),
        DependencySpec(package="sqlparse", spec=">=0.4,<1.0"),
        DependencySpec(package="openpyxl", spec=">=3.0,<4.0"),
    ]
    
    def __init__(self, **kwargs):
        """
        Initialize the MariaDB toolset.
        
        Args:
            **kwargs: Passed to parent constructor
        """
        super().__init__(**kwargs)
        
    def _get_connection_params(self, context: 'InteractionContext') -> Dict[str, Any]:
        """Get connection parameters from user config."""
        config = context.chat_user.tool_config("mariadb")
        return config.get("connection_params", MariaDBConnector.DEFAULT_CONFIG.copy())
    
    def _save_connection_params(self, context: 'InteractionContext', params: Dict[str, Any]):
        """Save connection parameters to user config."""
        config = context.chat_user.tool_config("mariadb")
        config["connection_params"] = params
        
    def _get_connector(self, context: 'InteractionContext') -> MariaDBConnector:
        """Get or create a database connector with current connection parameters."""
        cache = context.chat_user.tool_memcache("mariadb")
        
        if "connector" not in cache:
            params = self._get_connection_params(context)
            cache["connector"] = MariaDBConnector(**params)
            
        return cache["connector"]
    
    def _clear_connector(self, context: 'InteractionContext'):
        """Clear the cached connector to force reconnection."""
        cache = context.chat_user.tool_memcache("mariadb")
        if "connector" in cache:
            del cache["connector"]

    @agentc_tool()
    async def connect_database(
        self,
        context: 'InteractionContext',
        host: Optional[str] = None,
        port: Optional[int] = None,
        user: Optional[str] = None,
        password: Optional[str] = None,
        database: Optional[str] = None,
        save_connection: bool = False
    ) -> Dict[str, Any]:
        """
        Initialize a connection to a MariaDB database. Uses defaults if not provided.
        
        Args:
            context: The interaction context
            host: Database host address (default: 127.0.0.1)
            port: Database port number (default: 3306)
            user: Database username (default: root)
            password: Database password (default: empty string)
            database: Database name (default: auraroleplay)
            save_connection: Whether to save connection parameters for future use
            
        Returns:
            Dictionary with connection status and database info
        """
        try:
            # Just-in-time import
            try:
                import mysql.connector
            except ImportError:
                context.notifier.send_tool_error(
                    "mariadb_connect_database",
                    "Missing required package: mysql-connector-python. Please install dependencies."
                )
                return {"error": "Missing mysql-connector-python package"}
            
            # Update connection parameters with non-None values
            defaults = MariaDBConnector.DEFAULT_CONFIG
            params = {
                'host': host or defaults['host'],
                'port': port or defaults['port'],
                'user': user or defaults['user'],
                'password': password or defaults['password'],
                'database': database or defaults['database']
            }
            
            # Save connection params if requested
            if save_connection:
                self._save_connection_params(context, params)
            else:
                # Store in config for this session
                config = context.chat_user.tool_config("mariadb")
                config["connection_params"] = params
                
            # Clear cached connector to force new connection
            self._clear_connector(context)
            
            # Create a new connector with updated parameters
            connector = self._get_connector(context)
            
            # Test the connection by getting database info
            db_info = await connector.get_database_info()
            
            if "error" in db_info:
                return {"error": db_info['error']}
                
            return {
                "status": "success", 
                "message": f"Successfully connected to {params['database']} database on {params['host']}",
                "database_info": db_info
            }
            
        except Exception as e:
            error_msg = f"Failed to connect to database: {str(e)}"
            self.logger.error(error_msg)
            return {"error": error_msg}

    @agentc_tool()
    async def execute_query(
        self,
        context: 'InteractionContext',
        query: str,
        workspace_name: str = "project",
        file_path: Optional[str] = None,
        force_save: bool = False
    ) -> Dict[str, Any]:
        """
        Execute a SQL query on the MariaDB database.
        
        Args:
            context: The interaction context
            query: SQL query to execute (SELECT statements only)
            workspace_name: The name of the workspace to save records if desired
            file_path: Relative path to save the file in the workspace. If not provided, default name will be used
            force_save: Flag to force saving file

        Returns:
            Dictionary with query results and status
        """
        try:
            # Just-in-time imports
            try:
                import pandas as pd
            except ImportError:
                context.notifier.send_tool_error(
                    "mariadb_execute_query",
                    "Missing required package: pandas. Please install dependencies."
                )
                return {"error": "Missing pandas package"}

            if not query:
                return {"error": "Query cannot be empty."}
            
            connector = self._get_connector(context)
            
            # Run the query
            result = await connector.execute_query(query)

            # Check for errors in result
            if isinstance(result, dict) and "error" in result:
                return result

            await context.render_media(
                sent_by_class=self.__class__.__name__,
                sent_by_function='execute_query',
                content_type="text/html",
                content="<b>Query executed successfully</b>"
            )

            # Determine if we should save to file
            should_save = force_save
            if not should_save and result:
                # Check token count to decide if we should save
                result_size = self._count_tokens(str(result), context)
                should_save = result_size > 25000

            if should_save and result:
                try:
                    workspace_tool = self.get_dependency_as("workspace", WorkspaceTools, context)
                    if workspace_tool is None:
                        self.logger.warning("Workspace tool not available, cannot save results")
                    else:
                        df = pd.DataFrame(result)
                        
                        if file_path is None:
                            file_path = f'mariadb_query_results_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
                        
                        file_path = ensure_file_extension(file_path, 'xlsx')
                        unc_path = create_unc_path(workspace_name, file_path)

                        excel_buffer = create_excel_in_memory(df)

                        save_result = await workspace_tool.internal_write_bytes(
                            path=unc_path,
                            mode='write',
                            data=excel_buffer.getvalue()
                        )
                        os_path = os_file_system_path(workspace_tool, unc_path)

                        await context.render_media(
                            sent_by_class=self.__class__.__name__,
                            sent_by_function='execute_query',
                            content_type="text/html",
                            content=get_file_html(os_path, unc_path)
                        )
                        self.logger.debug(save_result)
                        
                        return {
                            "status": "success",
                            "message": f"Query executed successfully. Results saved to {unc_path}",
                            "row_count": len(result),
                            "file_path": unc_path
                        }
                except Exception as df_error:
                    self.logger.debug(f"Error saving results to file: {df_error}")
                    # Continue with normal result return even if save fails
            
            return {
                "status": "success",
                "results": result,
                "row_count": len(result) if isinstance(result, list) else 0
            }
            
        except Exception as e:
            error_msg = f"Error executing query: {str(e)}"
            self.logger.error(error_msg)
            return {"error": error_msg}

    @agentc_tool()
    async def get_tables(self, context: 'InteractionContext') -> Dict[str, Any]:
        """
        Get a list of all tables in the MariaDB database.
        
        Args:
            context: The interaction context
        
        Returns:
            Dictionary with list of tables and status
        """
        try:
            connector = self._get_connector(context)
                
            result = await connector.get_tables()
            
            if "error" in result:
                return result
                
            return {
                "status": "success",
                "message": result["message"],
                "tables": result["tables"]
            }
            
        except Exception as e:
            error_msg = f"Error getting tables: {str(e)}"
            self.logger.error(error_msg)
            return {"error": error_msg}

    @agentc_tool()
    async def get_table_schema(self, context: 'InteractionContext', table_name: str) -> Dict[str, Any]:
        """
        Get the schema for a specific table.
        
        Args:
            context: The interaction context
            table_name: Name of the table to get schema for
            
        Returns:
            Dictionary with table schema information
        """
        try:
            if not table_name:
                return {"error": "table_name parameter is required"}
                
            connector = self._get_connector(context)
                
            result = await connector.get_table_schema(table_name)
            
            if "error" in result:
                return result
                
            # Render schema as an HTML table for better readability
            schema_html = self._schema_to_html(result['schema'], table_name)
            await context.render_media(
                content_type="text/html",
                content=schema_html,
                name=f"{table_name}_schema.html"
            )
            
            return {
                "status": "success",
                "message": result["message"],
                "schema": result["schema"]
            }
            
        except Exception as e:
            error_msg = f"Error getting table schema: {str(e)}"
            self.logger.error(error_msg)
            return {"error": error_msg}

    @agentc_tool()
    async def get_database_info(self, context: 'InteractionContext') -> Dict[str, Any]:
        """
        Get general information about the database server and connection.
        
        Args:
            context: The interaction context
        
        Returns:
            Dictionary with database server information
        """
        try:
            connector = self._get_connector(context)
                
            result = await connector.get_database_info()
            
            if "error" in result:
                return result
                
            return {
                "status": "success",
                "message": result["message"],
                "info": {
                    "database_name": result["database_name"],
                    "server_version": result["server_version"],
                    "character_set": result["character_set"],
                    "collation": result["collation"],
                    "size_mb": result["size_mb"],
                    "host": result["host"],
                    "user": result["user"]
                }
            }
            
        except Exception as e:
            error_msg = f"Error getting database info: {str(e)}"
            self.logger.error(error_msg)
            return {"error": error_msg}

    def _schema_to_html(self, schema, table_name) -> str:
        """
        Convert schema information to HTML for display.
        
        Args:
            schema: List of column schema dictionaries
            table_name: Name of the table
            
        Returns:
            HTML string representation of the schema
        """
        html = f"""
        <html>
        <head>
            <style>
                table {{ border-collapse: collapse; width: 100%; font-family: sans-serif; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background-color: #f2f2f2; }}
                tr:nth-child(even) {{ background-color: #f9f9f9; }}
                .primary {{ color: #2E64FE; font-weight: bold; }}
                .nullable {{ color: #aaa; }}
            </style>
        </head>
        <body>
            <h2>Schema for table: {table_name}</h2>
            <table>
                <tr>
                    <th>Column Name</th>
                    <th>Data Type</th>
                    <th>Nullable</th>
                    <th>Primary Key</th>
                    <th>Default</th>
                    <th>Extra</th>
                </tr>
        """
        
        for col in schema:
            primary_class = 'class="primary"' if col["is_primary_key"] else ''
            nullable_class = 'class="nullable"' if col["is_nullable"] else ''
            
            html += f"""
                <tr {primary_class}>
                    <td>{col["column_name"]}</td>
                    <td>{col["data_type"]}</td>
                    <td {nullable_class}>{"YES" if col["is_nullable"] else "NO"}</td>
                    <td>{"YES" if col["is_primary_key"] else "NO"}</td>
                    <td>{col["default"] or "-"}</td>
                    <td>{col["extra"] or "-"}</td>
                </tr>
            """
            
        html += """
            </table>
        </body>
        </html>
        """
        
        return html

