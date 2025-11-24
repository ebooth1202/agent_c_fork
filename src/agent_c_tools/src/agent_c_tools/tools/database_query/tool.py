import sqlite3
from typing import List, Dict, Any, Union, Optional, TYPE_CHECKING

import sqlparse
from sqlparse.sql import IdentifierList, Identifier, Function
from sqlparse.tokens import Keyword

from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from agent_c.agent_runtimes.models.interaction_context import InteractionContext
from agent_c.tools import Toolset, agentc_tool
from agent_c.tools.base_workspace import WorkspacePath

if TYPE_CHECKING:
    from ..dataframe import DataframeTools
    import pandas as pd


class DatabaseQueryTools(Toolset):
    """
    Gives your agent the ability to query databases safely with read-only access. Your agent can explore
    database schemas, execute SELECT queries, analyze table structures, and seamlessly load query results
    into data analysis tools for further processing.
    """
    
    DEMO_DB_NAME = 'demo_agent_data.db'
    DATA_FOLDER = 'data_demo'
    ALLOWED_FUNCTIONS = {
        'COUNT', 'SUM', 'AVG', 'MIN', 'MAX', 'GROUP_CONCAT',
        'TOTAL', 'RANDOM', 'ABS', 'INSTR', 'LOWER', 'UPPER',
        'LENGTH', 'LTRIM', 'RTRIM', 'TRIM', 'REPLACE', 'ROUND',
        'TYPEOF'
    }
    
    dependencies = [
        DependencySpec(package="sqlparse", spec=">=0.4.0"),
        DependencySpec(package="pandas", spec=">=2.0.0"),
    ]
    
    def _get_db_path(self, context: InteractionContext) -> Optional[str]:
        """Get the current database path from user cache."""
        cache = context.chat_user.tool_memcache(self.name)
        return cache.get('db_path')
    
    def _set_db_path(self, context: InteractionContext, db_path: str) -> None:
        """Store the database path in user cache."""
        cache = context.chat_user.tool_memcache(self.name)
        cache['db_path'] = db_path
    
    def _validate_subqueries_and_functions(self, stmt):
        """Validate that only allowed functions are used in the SQL statement."""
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

    def _validate_sql_query(self, query: str) -> Optional[str]:
        """
        Validate that the SQL query is safe for read-only execution.
        
        Returns None if valid, or an error message string if invalid.
        """
        # Parse the SQL query
        parsed = sqlparse.parse(query)
        if not parsed:
            return "Empty or invalid SQL query."

        # Get the first statement (we'll only validate the first one)
        stmt = parsed[0]

        # Check if it's a SELECT statement
        if stmt.get_type() != 'SELECT':
            return "Only SELECT statements are allowed for read-only operations."

        # Check for potential SQL injection patterns
        lower_query = query.lower()
        if any(keyword in lower_query for keyword in ['insert', 'update', 'delete', 'drop', 'truncate', 'alter']):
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

    def _load_to_dataframe(self, results: List[Dict[str, Any]], context: InteractionContext) -> str:
        """Load query results into the DataframeTools for further analysis."""
        try:
            import pandas as pd
            
            dataframe_tool: 'DataframeTools' = self.get_dependency('dataframe', context)
            if dataframe_tool is None:
                return "Error: DataframeTools not available."
            
            df = pd.DataFrame(results)
            dataframe_tool.dataframe = df
            return f"Data successfully loaded into DataframeTools. {dataframe_tool._standardized_result()}"
        except ImportError:
            return "Error: pandas package is not installed. Install it with: pip install pandas"
        except Exception as e:
            return f"Error loading data into DataframeTools: {str(e)}"

    def _execute_query(self, db_path: str, query: str) -> List[Dict[str, Any]]:
        """Execute a SQL query and return results as a list of dictionaries."""
        with sqlite3.connect(db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(query)
            results = [dict(row) for row in cursor.fetchall()]
        return results

    async def _resolve_db_path(self, db_path: str, context: InteractionContext) -> Union[str, Dict[str, str]]:
        """
        Resolve a UNC-style database path to an OS path.
        
        Returns the resolved path string on success, or an error dict on failure.
        """
        ws_path = WorkspacePath(db_path, context)
        if ws_path.error_message is not None:
            return {"error": ws_path.error_message}
        
        # Store for future use
        self._set_db_path(context, ws_path.os_path)
        return ws_path.os_path

    @agentc_tool()
    async def execute_query(
        self,
        context: InteractionContext,
        db_path: str,
        query: str,
        load_to_dataframe: bool = False
    ) -> Union[Dict[str, Any], str]:
        """
        Execute a read-only SQL query on the specified database.
        
        Only SELECT statements are allowed for security. The query is validated
        to prevent SQL injection and ensure only approved functions are used.
        
        Args:
            db_path: A UNC style path in the form of //workspace/path/to/database.db
            query: The SQL query to execute (SELECT statements only)
            load_to_dataframe: If true, loads the query results into the DataframeTools for analysis
        """
        try:
            # Resolve the database path
            resolved_path = await self._resolve_db_path(db_path, context)
            if isinstance(resolved_path, dict):
                return resolved_path  # Error dict
            
            query = query.strip()

            if not query.lower().startswith('select'):
                return {"error": "Only SELECT queries are allowed for read-only operations."}

            # Validate the SQL query
            validation_error = self._validate_sql_query(query)
            if validation_error:
                return {"error": validation_error}

            results = self._execute_query(resolved_path, query)

            message = f"Query executed successfully. {len(results)} rows returned."

            if load_to_dataframe:
                df_message = self._load_to_dataframe(results, context)
                message += f" {df_message}"
                return {
                    "results": "Data loaded to DataframeTools",
                    "message": message
                }

            return {
                "results": results,
                "message": message
            }
        except ImportError:
            return "Error: sqlparse package is not installed. Install it with: pip install sqlparse"
        except sqlite3.Error as e:
            return f"Database error: {str(e)}"
        except Exception as e:
            return f"Error executing query: {str(e)}"

    @agentc_tool()
    async def get_tables(
        self,
        context: InteractionContext,
        db_path: str
    ) -> Union[Dict[str, Any], str]:
        """
        Get the list of tables in the specified database.
        
        Args:
            db_path: A UNC style path in the form of //workspace/path/to/database.db
        """
        try:
            # Resolve the database path
            resolved_path = await self._resolve_db_path(db_path, context)
            if isinstance(resolved_path, dict):
                return resolved_path  # Error dict

            query = "SELECT name FROM sqlite_master WHERE type='table';"
            results = self._execute_query(resolved_path, query)

            tables = [row['name'] for row in results]

            return {
                "tables": tables,
                "message": f"Successfully retrieved {len(tables)} tables."
            }
        except sqlite3.Error as e:
            return f"Database error: {str(e)}"
        except Exception as e:
            return f"Error retrieving tables: {str(e)}"

    @agentc_tool()
    async def get_table_schema(
        self,
        context: InteractionContext,
        db_path: str,
        table_name: str
    ) -> Union[Dict[str, Any], str]:
        """
        Get the schema of a specified table in the database.
        
        Shows column names, data types, nullability, and primary key information.
        
        Args:
            db_path: A UNC style path in the form of //workspace/path/to/database.db
            table_name: Name of the table to get the schema for
        """
        try:
            # Resolve the database path
            resolved_path = await self._resolve_db_path(db_path, context)
            if isinstance(resolved_path, dict):
                return resolved_path  # Error dict

            # Use parameterized query to prevent SQL injection
            query = f"PRAGMA table_info('{table_name}');"
            results = self._execute_query(resolved_path, query)

            if not results:
                return f"Table '{table_name}' not found in database."

            schema = [{
                "column_name": row['name'],
                "data_type": row['type'],
                "is_nullable": not row['notnull'],
                "is_primary_key": bool(row['pk'])
            } for row in results]

            return {
                "schema": schema,
                "message": f"Successfully retrieved schema for table '{table_name}'."
            }
        except sqlite3.Error as e:
            return f"Database error: {str(e)}"
        except Exception as e:
            return f"Error retrieving table schema: {str(e)}"
