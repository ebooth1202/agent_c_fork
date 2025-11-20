import io
import re
import json
import time
import random
import string
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any, TYPE_CHECKING

from agent_c.serializers.yaml import YAMLStringSerializer

if TYPE_CHECKING:
    import numpy as np
    import pandas as pd
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

from agent_c.tools import agentc_tool, Toolset
from agent_c.tools.base_workspace import WorkspacePath
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from ...helpers.media_file_html_helper import get_file_html
from ...helpers.path_helper import ensure_file_extension, create_unc_path


class DataframeTools(Toolset):
    """
    Gives your agent powerful data analysis capabilities to work with spreadsheets, CSV files, and databases.
    Your agent can load, clean, transform, analyze data, create statistical summaries, perform correlations,
    and generate detailed reports to help you understand and extract insights from your data.
    """
    DEFAULT_DATA_FOLDER = 'dataframe_data'
    MAX_DATAFRAME_TOKEN_SIZE = 35000
    name = 'dataframe'
    
    dependencies = [
        DependencySpec(package="pandas", spec=">=2.0,<3"),
        DependencySpec(package="numpy", spec=">=1.24,<2"),
        DependencySpec(package="openpyxl", spec=">=3.0"),
        # Optional dependencies
        DependencySpec(package="ydata-profiling", import_name="ydata_profiling"),
        DependencySpec(package="scipy"),
        DependencySpec(package="scikit-learn", import_name="sklearn"),
    ]

    def __init__(self):
        super().__init__()
        self.key_prefix = 'df_'  # for unique dataframe cache keys

    # Helper methods for state management using tool_memcache
    def _get_dataframe(self, context: 'InteractionContext') -> Optional['pd.DataFrame']:
        """Get the main dataframe from user's tool cache."""
        cache = context.chat_user.tool_memcache(self.name)
        return cache.get('dataframe')

    def _set_dataframe(self, context: 'InteractionContext', df: Optional['pd.DataFrame']):
        """Set the main dataframe in user's tool cache."""
        cache = context.chat_user.tool_memcache(self.name)
        cache['dataframe'] = df

    def _get_temp_dataframe(self, context: 'InteractionContext') -> Optional['pd.DataFrame']:
        """Get the temporary dataframe from user's tool cache."""
        cache = context.chat_user.tool_memcache(self.name)
        return cache.get('temp_dataframe')

    def _set_temp_dataframe(self, context: 'InteractionContext', df: Optional['pd.DataFrame']):
        """Set the temporary dataframe in user's tool cache."""
        cache = context.chat_user.tool_memcache(self.name)
        cache['temp_dataframe'] = df

    def _standardized_result(self, context: 'InteractionContext', additional_json: Optional[Dict] = None, message: Optional[str] = None) -> str:
        """Generate a standardized result JSON with dataframe info."""
        dataframe = self._get_dataframe(context)
        if dataframe is None:
            return YAMLStringSerializer.serialize({"error": "No DataFrame is currently loaded."})

        result = {
            "shape": dataframe.shape,
            "columns": dataframe.columns.tolist(),
            "dtypes": dataframe.dtypes.astype(str).to_dict()
        }

        if message:
            result["message"] = message

        if additional_json:
            result.update(additional_json)

        return YAMLStringSerializer.serialize(result)

    def _is_dataframe_too_big(self, dataframe_str: str, context: 'InteractionContext') -> bool:
        """Check if dataframe string representation is too large for token budget."""
        try:
            token_count = self._count_tokens(dataframe_str, context)
            return token_count > self.MAX_DATAFRAME_TOKEN_SIZE
        except Exception:
            # If we can't count tokens, assume it's too big to be safe
            return True

    def _generate_unique_key(self, context: 'InteractionContext', base_key: Optional[str] = None) -> str:
        """Generate a unique key for storing DataFrames in cache."""
        timestamp = int(time.time() * 1000)  # millisecond timestamp
        random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))

        if base_key:
            # If a base_key is provided, use it and append a number if necessary
            key = f"{self.key_prefix}{base_key}"
            counter = 1
            while context.tool_cache.get(key) is not None:
                key = f"{self.key_prefix}{base_key}_{counter}"
                counter += 1
        else:
            # If no base_key, use timestamp and random string
            key = f"{self.key_prefix}{timestamp}_{random_string}"

        return key

    async def _load_data_from_bytes(self, context: 'InteractionContext', file_bytes: bytes, file_extension: str, file_path: Optional[str] = None) -> str:
        """
        Load data from bytes instead of a file path.
        
        Args:
            context: The interaction context
            file_bytes: The file content as bytes
            file_extension: The file extension (e.g., '.csv', '.xlsx') to determine the bytes file type
            file_path: Optional file path for informational purposes
            
        Returns:
            Result message as string
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        try:
            # Create a BytesIO object from the bytes
            bytes_io = io.BytesIO(file_bytes)
            
            # Use the appropriate pandas read method based on file extension
            if file_extension == '.csv':
                dataframe = pd.read_csv(bytes_io, parse_dates=True)
            elif file_extension in ['.xlsx', '.xls']:
                dataframe = pd.read_excel(bytes_io, parse_dates=True)
            elif file_extension == '.pkl':
                dataframe = pd.read_pickle(bytes_io)
            elif file_extension == '.json':
                dataframe = pd.read_json(bytes_io)
            elif file_extension in ['.h5', '.hdf5']:
                # HDF5 requires a filename, not possible with just bytes
                return YAMLStringSerializer.serialize({"error": f"HDF5 files must be loaded from a file path, not from bytes"})
            elif file_extension == '.feather':
                dataframe = pd.read_feather(bytes_io)
            elif file_extension == '.parquet':
                dataframe = pd.read_parquet(bytes_io)
            else:
                return YAMLStringSerializer.serialize({"error": f"Unsupported file type: {file_extension}"})

            if dataframe is None:
                return YAMLStringSerializer.serialize({"error": "Error loading from bytes"})

            self._set_dataframe(context, dataframe)
            message = f"DataFrame loaded successfully from bytes."
            if file_path:
                message += f" Loaded from: {file_path}"
            return self._standardized_result(context, message=message)
        except Exception as e:
            self.logger.error(f'Error loading from bytes: {e}')
            return YAMLStringSerializer.serialize({"error": f"Error loading from bytes: {str(e)}"})

    @agentc_tool()
    async def load_data(self, context: 'InteractionContext', path: str) -> str:
        """
        Load a data file into a DataFrame from a UNC style workspace path.
        
        Supports CSV, Excel (.xlsx, .xls), Pickle, JSON, Feather, and Parquet formats.
        
        Args:
            path: The full UNC path to the file to load (//workspace/path/to/file)
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        unc_path = WorkspacePath(path, context)
        if unc_path.error_message is not None:
            return YAMLStringSerializer.serialize({"error": unc_path.error_message})

        try:
            # Read file bytes from workspace
            file_bytes = await unc_path.workspace.read_bytes_internal(unc_path.path)
            file_extension = Path(unc_path.path).suffix.lower()
            
            # Use our helper method to load from bytes
            return await self._load_data_from_bytes(context, file_bytes, file_extension, path)
        except Exception as e:
            self.logger.error(f'Error reading file from workspace: {e}')
            return YAMLStringSerializer.serialize({"error": f"Error reading file from workspace: {str(e)}"})

    @agentc_tool()
    async def load_data_from_bytes(self, context: 'InteractionContext', file_bytes: str, file_extension: str) -> str:
        """
        Load data directly from bytes into a DataFrame.
        
        Args:
            file_bytes: The file content as a base64-encoded string
            file_extension: The file extension (e.g., ".csv", ".xlsx") to determine the file type
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        try:
            import base64
            # Decode the base64 string to bytes
            file_bytes_decoded = base64.b64decode(file_bytes)
            
            # Use our helper method to load from bytes
            return await self._load_data_from_bytes(context, file_bytes_decoded, file_extension)
        except Exception as e:
            self.logger.error(f'Error loading data from bytes: {e}')
            return YAMLStringSerializer.serialize({"error": f"Error loading data from bytes: {str(e)}"})

    @agentc_tool()
    async def store_dataframe_to_cache(
        self,
        context: 'InteractionContext',
        data_key: Optional[str] = None,
        expire: int = 3600
    ) -> str:
        """
        Store a DataFrame in the tool_cache using parquet format.
        
        This is necessary if the dataframe will be used by the visualization tool.
        
        Args:
            data_key: The key for storing the DataFrame in the tool_cache (auto-generated if not provided)
            expire: Time in seconds until the cached data expires (default: 3600)
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return "error: pandas library not available"

        try:
            if data_key is None:
                data_key = self._generate_unique_key(context)
            
            dataframe = self._get_dataframe(context)
            if dataframe is None or dataframe.empty:
                return "error No DataFrame is in memory. Unable to save to cache. Please load data first"

            # Convert DataFrame to parquet format
            parquet_buffer = io.BytesIO()
            dataframe.to_parquet(parquet_buffer, engine='auto', compression='snappy')
            parquet_data = parquet_buffer.getvalue()

            # Store the parquet data in the tool_cache
            context.tool_cache.set(data_key, parquet_data, expire=expire)
            self.logger.info(f"DataFrame stored in tool_cache with key: {data_key}")
            return YAMLStringSerializer.serialize({"message": f"DataFrame stored in tool_cache with key: {data_key}", "cache_key": data_key})
        except Exception as e:
            self.logger.error(f"Error storing DataFrame in cache: {str(e)}")
            return YAMLStringSerializer.serialize({"error": f"Error storing DataFrame: {str(e)}"})

    @agentc_tool()
    async def load_cached_dataframe(self, context: 'InteractionContext', data_key: str) -> str:
        """
        Load a parquet formatted DataFrame from the tool_cache.
        
        Args:
            data_key: The key for retrieving the DataFrame from the tool_cache
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        try:
            parquet_data = context.tool_cache.get(data_key)
            if parquet_data is None:
                return YAMLStringSerializer.serialize({"error": f"DataFrame not found with key: {data_key}"})

            # Read the parquet data back into a DataFrame
            dataframe = pd.read_parquet(io.BytesIO(parquet_data))
            self._set_dataframe(context, dataframe)

            # Return basic info about the DataFrame
            return self._standardized_result(context, message=f"DataFrame retrieved successfully with key: {data_key}")
        except Exception as e:
            self.logger.error(f"Error loading DataFrame from cache: {str(e)}")
            return YAMLStringSerializer.serialize({"error": f"Error retrieving DataFrame: {str(e)}"})

    @agentc_tool()
    async def json_to_dataframe(self, context: 'InteractionContext', json_data: str) -> str:
        """
        Load a JSON string into a pandas DataFrame.
        
        Args:
            json_data: JSON string to convert into a DataFrame
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        if not json_data:
            return YAMLStringSerializer.serialize({"error": "No JSON data provided."})

        try:
            # Parse the JSON data
            data = json.loads(json_data)

            # Convert to DataFrame
            dataframe = pd.DataFrame(data)
            self._set_dataframe(context, dataframe)

            return self._standardized_result(context, message="DataFrame successfully created from JSON data")

        except json.JSONDecodeError:
            return YAMLStringSerializer.serialize({"error": "Invalid JSON data"})
        except Exception as e:
            return YAMLStringSerializer.serialize({"error": f"Error: {str(e)}"})

    @agentc_tool()
    async def add_column(
        self,
        context: 'InteractionContext',
        column_name: str,
        column_value_or_expression: Optional[str] = None,
        is_expression: bool = False
    ) -> str:
        """
        Add a new column to the existing DataFrame.
        
        The column added can be a direct value or an expression to be evaluated.
        For date math, use only valid pandas expressions. For example:
        - Add 5 days: 'df["date_column"] + pd.Timedelta(days=5)'
        - Subtract dates: '(pd.to_datetime(df["actualclosedate"]) - pd.to_datetime(df["createdon"])).dt.days'
        - Extract date part: 'df["new_column"].dt.year'
        
        Args:
            column_name: The name of the new column to add
            column_value_or_expression: The value or expression for the new column
            is_expression: Indicates if the column_value_or_expression is an expression to be evaluated
        """
        try:
            import pandas as pd
            import numpy as np
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas and numpy must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas/numpy library not available"})

        dataframe = self._get_dataframe(context)
        if dataframe is None:
            return YAMLStringSerializer.serialize({"error": "No DataFrame is loaded. Please load a file first."})
        
        self.logger.info(
            f'Adding column {column_name} with value {column_value_or_expression}. Expression flag is: {is_expression}')
        
        try:
            if is_expression:
                try:
                    eval_context = {
                        'pd': pd,
                        'np': np,
                        'datetime': datetime,
                        'dataframe': dataframe,
                        'df': dataframe
                    }

                    # Add all column names to the context
                    for col in dataframe.columns:
                        eval_context[col] = dataframe[col]

                    def replace_column_names(match):
                        column_name_match = match.group(1)
                        if column_name_match in dataframe.columns:
                            return f"dataframe['{column_name_match}']"
                        return match.group(0)

                    # Preprocess the expression
                    modified_value = column_value_or_expression.replace('df[', 'dataframe[')
                    modified_value = modified_value.replace('df.', 'dataframe.')

                    # Replace column names, but not within quotes or function calls
                    modified_value = re.sub(r'(?<![\w\'"])(\w+)(?![\w\'"])', replace_column_names, modified_value)

                    # Wrap the entire expression in parentheses to ensure it's evaluated as a whole
                    modified_value = f"({modified_value})"

                    result = eval(modified_value, eval_context)

                    if isinstance(result, pd.Series):
                        dataframe[column_name] = result
                    elif isinstance(result, pd.Timedelta):
                        dataframe[column_name] = result.total_seconds() / (24 * 60 * 60)  # Convert to days
                    else:
                        dataframe[column_name] = pd.Series(result, index=dataframe.index)

                    self._set_dataframe(context, dataframe)
                    return self._standardized_result(
                        context,
                        message=f"Column {column_name} added successfully using expression"
                    )
                except Exception as e:
                    return YAMLStringSerializer.serialize({"error": f"Error adding column: Custom eval failed. Error: {str(e)}"})
            else:
                # If not an expression, just assign the value directly
                dataframe[column_name] = column_value_or_expression
                self._set_dataframe(context, dataframe)
                return self._standardized_result(
                    context,
                    message=f"Dataframe has a new column. See new list of columns and dataframe shape."
                )
        except Exception as e:
            self.logger.error(f'Error adding column: {str(e)}')
            return YAMLStringSerializer.serialize({"error": f"Error adding column: {str(e)}"})

    @agentc_tool()
    async def drop_column(self, context: 'InteractionContext', column_name: str) -> str:
        """
        Drop a column from the DataFrame.
        
        Args:
            column_name: The name of the column to drop
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        dataframe = self._get_dataframe(context)
        if dataframe is None or dataframe.empty:
            return YAMLStringSerializer.serialize({"error": "No DataFrame is loaded or it is empty. Please load data file first before dropping columns."})
        
        self.logger.info(f'Dropping column: {column_name}')
        if column_name not in dataframe.columns:
            return YAMLStringSerializer.serialize({"error": f"Column {column_name} does not exist in the DataFrame."})

        try:
            dataframe.drop(columns=[column_name], inplace=True)
            self._set_dataframe(context, dataframe)
            return self._standardized_result(context, message=f"Column {column_name} dropped successfully.")
        except Exception as e:
            self.logger.error(f'Error dropping column: {e}')
            return YAMLStringSerializer.serialize({"error": f"Error dropping column: {str(e)}"})

    @agentc_tool()
    async def rename_columns(self, context: 'InteractionContext', renaming_map: Dict[str, str]) -> str:
        """
        Rename columns in the DataFrame.
        
        Args:
            renaming_map: A dictionary mapping old column names to new names
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        dataframe = self._get_dataframe(context)
        if dataframe is None or dataframe.empty:
            return YAMLStringSerializer.serialize({"error": "No DataFrame is loaded or it is empty. Please load data file first before renaming columns."})
        
        self.logger.info(f'Renaming columns: {renaming_map}')
        try:
            dataframe.rename(columns=renaming_map, inplace=True)
            self._set_dataframe(context, dataframe)
            return self._standardized_result(
                context,
                message=f"Columns renamed successfully to {list(renaming_map.values())}."
            )
        except Exception as e:
            self.logger.error(f'Error renaming columns: {e}')
            return YAMLStringSerializer.serialize({"error": f"Error renaming columns: {str(e)}"})

    @agentc_tool()
    async def sort_dataframe(
        self,
        context: 'InteractionContext',
        by: List[str],
        ascending: bool = True
    ) -> str:
        """
        Sort the DataFrame.
        
        Args:
            by: List of column names to sort by
            ascending: Sort in ascending order (default: True)
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        dataframe = self._get_dataframe(context)
        if dataframe is None or dataframe.empty:
            return YAMLStringSerializer.serialize({"error": "No DataFrame is loaded or it is empty. Please load data file first before sorting"})
        
        self.logger.info(f'Sorting DataFrame by {by} in {"ascending" if ascending else "descending"} order.')
        try:
            dataframe.sort_values(by=by, ascending=ascending, inplace=True)
            self._set_dataframe(context, dataframe)
            return self._standardized_result(
                context,
                message=f'DataFrame sorted by {by} in {"ascending" if ascending else "descending"} order.'
            )
        except Exception as e:
            self.logger.error(f'Error sorting DataFrame: {e}')
            return YAMLStringSerializer.serialize({"error": f"Error sorting DataFrame: {str(e)}"})

    @agentc_tool()
    async def filter_dataframe(self, context: 'InteractionContext', condition: str) -> str:
        """
        Filter rows in the DataFrame based on the provided pandas query condition.
        
        Use column names and comparison operators to define conditions.
        Examples: 'age > 30', "status == 'active'", 'income <= 50000'.
        This uses the pandas query method and creates a copy without modifying the original.
        
        Args:
            condition: The condition to filter rows by, using column names and comparison operators
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        dataframe = self._get_dataframe(context)
        if dataframe is None:
            return YAMLStringSerializer.serialize({"error": "No DataFrame is loaded. Please load data file first."})

        self.logger.info(f'Using pandas query function to filter based on condition: {condition}')

        try:
            temp_dataframe = dataframe.copy(deep=True)
            temp_dataframe.query(condition, inplace=True)
            self._set_temp_dataframe(context, temp_dataframe)

            # Store to cache and check size
            data_key = self._generate_unique_key(context)
            from pandas._typing import WriteBuffer
            parquet_buffer = io.BytesIO()
            temp_dataframe.to_parquet(parquet_buffer, engine='auto', compression='snappy')
            parquet_data = parquet_buffer.getvalue()
            context.tool_cache.set(data_key, parquet_data, expire=3600)

            result_json = temp_dataframe.to_json(orient='records')
            if self._is_dataframe_too_big(result_json, context):
                return  YAMLStringSerializer.serialize({
                    "message": "The resulting filtered dataframe is too big and was stored to cache. Load from cache if performing sequential dependent actions on a dataframe.",
                    "cache_key": data_key,
                    "shape": temp_dataframe.shape,
                    "columns": temp_dataframe.columns.tolist()
                })
            else:
                return YAMLStringSerializer.serialize({
                    "message": "DataFrame filtered successfully",
                    "cache_key": data_key,
                    "data": json.loads(result_json)
                })

        except Exception as e:
            self.logger.error(f'Error filtering rows by condition: {condition}. Error: {e}')
            return f"Error filtering rows: {str(e)}"

    @agentc_tool()
    async def group_by_and_agg(
        self,
        context: 'InteractionContext',
        group_by: List[str],
        aggregations: Dict[str, Any]
    ) -> str:
        """
        Call dataframe.groupby(by).agg(aggregations) function.
        
        This creates a copy of the dataframe and does not modify the original.
        The result will be saved in tool_cache.
        
        Args:
            group_by: List of column names to group by
            aggregations: A dictionary of aggregations for pandas DataFrame.groupby().agg() method
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return "error: pandas library not available"

        dataframe = self._get_dataframe(context)
        if dataframe is None or dataframe.empty:
            return "error No DataFrame is loaded or it is empty. Please load data file first before grouping and aggregating."

        self.logger.info(f'Grouping by {group_by} and aggregating by {aggregations}')
        try:
            temp_dataframe = dataframe.copy(deep=True)
            grouped_df = temp_dataframe.groupby(group_by).agg(aggregations)
            # Reset the index to make the groupby column(s) regular column(s)
            grouped_df = grouped_df.reset_index()

            # Flatten multi-level column names if they exist
            grouped_df.columns = [f'{col[0]}_{col[1]}' if isinstance(col, tuple) else col for col in grouped_df.columns]

            self._set_temp_dataframe(context, grouped_df)

            # Store to cache and check size
            data_key = self._generate_unique_key(context)
            parquet_buffer = io.BytesIO()
            grouped_df.to_parquet(parquet_buffer, engine='auto', compression='snappy')
            parquet_data = parquet_buffer.getvalue()
            context.tool_cache.set(data_key, parquet_data, expire=3600)

            result_json = grouped_df.to_json(orient='records')
            if self._is_dataframe_too_big(result_json, context):
                return YAMLStringSerializer.serialize({
                    "message": "The resulting grouped and aggregated dataframe is too big and was stored to cache.",
                    "cache_key": data_key,
                    "shape": grouped_df.shape,
                    "columns": grouped_df.columns.tolist()
                })
            else:
                return YAMLStringSerializer.serialize({
                    "message": "DataFrame grouped and aggregated successfully",
                    "cache_key": data_key,
                    "data": json.loads(result_json)
                })

        except Exception as e:
            self.logger.error(f'Error grouping by {group_by} and aggregating by {aggregations}')
            return f"Error grouping and aggregating: {str(e)}"

    @agentc_tool()
    async def agg(self, context: 'InteractionContext', aggregations: Dict[str, Any]) -> str:
        """
        Call as though this was a pandas dataframe.agg call.
        
        This creates a copy of the dataframe and does not modify the original.
        The result will be saved in tool_cache.
        
        Args:
            aggregations: A dictionary of aggregations for pandas DataFrame.agg() method
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return "error: pandas library not available"

        dataframe = self._get_dataframe(context)
        if dataframe is None or dataframe.empty:
            return "error No DataFrame is loaded or it is empty. Please load data file first before aggregating"

        self.logger.info(f'Aggregating by {aggregations}.')
        try:
            temp_dataframe = dataframe.copy(deep=True)
            grouped_df = temp_dataframe.agg(aggregations)

            # If the result is a Series (single aggregation), convert it to a DataFrame
            if isinstance(grouped_df, pd.Series):
                grouped_df = grouped_df.to_frame().T

            # Reset the index if it's not already a range index
            if not isinstance(grouped_df.index, pd.RangeIndex):
                grouped_df = grouped_df.reset_index()

            # Flatten multi-level column names if they exist
            grouped_df.columns = [f'{col[0]}_{col[1]}' if isinstance(col, tuple) else col for col in grouped_df.columns]

            self._set_temp_dataframe(context, grouped_df)

            # Store to cache and check size
            data_key = self._generate_unique_key(context)
            parquet_buffer = io.BytesIO()
            grouped_df.to_parquet(parquet_buffer, engine='auto', compression='snappy')
            parquet_data = parquet_buffer.getvalue()
            context.tool_cache.set(data_key, parquet_data, expire=3600)

            result_json = grouped_df.to_json(orient='records')
            if self._is_dataframe_too_big(result_json, context):
                return YAMLStringSerializer.serialize({
                    "message": "The resulting aggregated dataframe is too big and was stored to cache.",
                    "cache_key": data_key,
                    "shape": grouped_df.shape,
                    "columns": grouped_df.columns.tolist()
                })
            else:
                return YAMLStringSerializer.serialize({
                    "message": "DataFrame aggregated successfully",
                    "cache_key": data_key,
                    "data": json.loads(result_json)
                })

        except Exception as e:
            self.logger.error(f'Error Aggregating by {aggregations} on DataFrame: {e}')
            return YAMLStringSerializer.serialize({"error": f"Error aggregating DataFrame: {str(e)}"})

    @agentc_tool()
    async def summarize_dataframe(self, context: 'InteractionContext') -> str:
        """
        Get summary statistics for the DataFrame.
        
        Returns descriptive statistics that summarize the central tendency,
        dispersion and shape of a dataset's distribution.
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return "error pandas library not available"

        dataframe = self._get_dataframe(context)
        if dataframe is None or dataframe.empty:
            return "error No DataFrame is loaded or it is empty."

        try:
            summary = dataframe.describe().to_json()
            return summary
        except Exception as e:
            self.logger.error(f'Error summarizing DataFrame: {str(e)}')
            return f"Error summarizing DataFrame: {str(e)}"

    @agentc_tool()
    async def calculate_correlations(
        self,
        context: 'InteractionContext',
        columns: Optional[List[str]] = None,
        method: str = 'pearson'
    ) -> str:
        """
        Calculate simple correlations between specified columns in the DataFrame.
        
        Args:
            columns: List of column names to calculate correlations for. If not provided, all numeric columns will be used
            method: The correlation method to use: "pearson", "kendall", or "spearman" (default: "pearson")
        """
        try:
            import pandas as pd
            import numpy as np
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas and numpy must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas/numpy library not available"})

        dataframe = self._get_dataframe(context)
        if dataframe is None or dataframe.empty:
            return"error No DataFrame is loaded or it is empty. Please load data file first before calculating correlations."

        self.logger.info(f'Calculating correlations for columns: {columns} using method: {method}')
        try:
            # Check for valid column names
            if columns:
                invalid_columns = set(columns) - set(dataframe.columns)
                if invalid_columns:
                    return f"error: Invalid column names: {", ".join(invalid_columns)}'"
                df_subset = dataframe[columns]
            else:
                df_subset = dataframe.select_dtypes(include=[np.number])

            # Check if we have any numeric columns
            if df_subset.empty:
                return "error: No numeric columns available for correlation calculation."

            # Handle missing values
            df_subset = df_subset.dropna()
            if df_subset.empty:
                return "error All data is missing after dropping NA values."

            # Calculate correlation
            corr_matrix = df_subset.corr(method=method)

            return corr_matrix.to_json(orient='split')
        except Exception as e:
            self.logger.error(f'Error calculating correlations: {str(e)}')
            return f"Error calculating correlations: {str(e)}"

    @agentc_tool()
    async def calculate_complex_correlation(
        self,
        context: 'InteractionContext',
        x: str,
        y: str,
        method: str = 'pearson',
        lag: int = 0,
        partial: Optional[List[str]] = None
    ) -> str:
        """
        Calculate complex correlations with options for lagged correlations and partial correlations.
        
        Args:
            x: The name of the first column for correlation
            y: The name of the second column for correlation
            method: The correlation method to use: "pearson", "kendall", or "spearman" (default: "pearson")
            lag: The number of periods to lag one of the columns. Use positive for forward lag, negative for backward lag (default: 0)
            partial: List of column names to partial out for partial correlation
        """
        try:
            import pandas as pd
            import numpy as np
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas and numpy must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas/numpy library not available"})

        dataframe = self._get_dataframe(context)
        if dataframe is None or dataframe.empty:
            return YAMLStringSerializer.serialize({"error": "No DataFrame is loaded or it is empty. Please load data file first before calculating correlations."})

        if partial is None:
            partial = []

        self.logger.info(
            f'Calculating complex correlation for columns: {x}, {y} with method: {method}, lag: {lag}, partial: {partial}')
        
        try:
            # Check for valid column names
            all_columns = [x, y] + partial
            invalid_columns = set(all_columns) - set(dataframe.columns)
            if invalid_columns:
                return YAMLStringSerializer.serialize({"error": f'Invalid column names: {", ".join(invalid_columns)}'})

            df = dataframe[all_columns].copy()

            # Check for non-numeric data
            non_numeric_columns = df.select_dtypes(exclude=[np.number]).columns
            if not non_numeric_columns.empty:
                return YAMLStringSerializer.serialize({"error": f'Non-numeric data in columns: {", ".join(non_numeric_columns)}'})

            # Handle missing values
            df = df.dropna()
            if df.empty:
                return YAMLStringSerializer.serialize({"error": "All data is missing after dropping NA values."})

            if lag != 0:
                df[f'{x}_lagged'] = df[x].shift(lag)
                x = f'{x}_lagged'
                df = df.dropna()  # Drop NA values again after lagging
                if df.empty:
                    return YAMLStringSerializer.serialize({"error": "All data is missing after applying lag."})

            if partial:
                try:
                    from scipy.stats import pearsonr
                    from sklearn.linear_model import LinearRegression
                except ImportError:
                    await context.send_tool_error(
                        self.name,
                        ":::warning\nPartial correlation requires scipy and scikit-learn to be installed"
                    )
                    return YAMLStringSerializer.serialize({"error": "scipy and sklearn required for partial correlation"})

                # Residualize x and y
                x_model = LinearRegression().fit(df[partial], df[x])
                y_model = LinearRegression().fit(df[partial], df[y])
                x_resid = df[x] - x_model.predict(df[partial])
                y_resid = df[y] - y_model.predict(df[partial])

                corr, p_value = pearsonr(x_resid, y_resid)
            else:
                try:
                    from scipy.stats import pearsonr, spearmanr, kendalltau
                except ImportError:
                    await context.send_tool_error(
                        self.name,
                        ":::warning\nCorrelation p-values require scipy to be installed"
                    )
                    return YAMLStringSerializer.serialize({"error": "scipy required for p-values"})

                corr = df[x].corr(df[y], method=method)
                # Calculate p-value
                if method == 'pearson':
                    _, p_value = pearsonr(df[x], df[y])
                elif method == 'spearman':
                    _, p_value = spearmanr(df[x], df[y])
                elif method == 'kendall':
                    _, p_value = kendalltau(df[x], df[y])
                else:
                    p_value = None

            return YAMLStringSerializer.serialize({
                'correlation': corr,
                'p_value': p_value,
                'method': method,
                'lag': lag,
                'partial': partial if partial else None,
                'sample_size': len(df)
            })
        except Exception as e:
            self.logger.error(f'Error calculating complex correlation: {str(e)}')
            return YAMLStringSerializer.serialize({"error": f"Error calculating complex correlation: {str(e)}"})

    @agentc_tool()
    async def display_records(self, context: 'InteractionContext', limit: Optional[int] = None) -> str:
        """
        Pretty prints the DataFrame FOR THE USER to the UI.
        
        Args:
            limit: User specified limit on the number of records to display (optional)
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        dataframe = self._get_dataframe(context)
        if dataframe is None:
            return YAMLStringSerializer.serialize({"error": "No DataFrame is loaded. Please load data file first."})

        # Determine which subset to display
        df_to_display = dataframe
        if limit:
            df_to_display = dataframe.head(limit)

        # Store to cache
        data_key = self._generate_unique_key(context)
        parquet_buffer = io.BytesIO()
        df_to_display.to_parquet(parquet_buffer, engine='auto', compression='snappy')
        parquet_data = parquet_buffer.getvalue()
        context.tool_cache.set(data_key, parquet_data, expire=3600)

        result_json = df_to_display.to_json(orient='records')
        if self._is_dataframe_too_big(result_json, context):
            return YAMLStringSerializer.serialize({
                "message": "The requested display records dataframe is too big and was stored to cache.",
                "cache_key": data_key,
                "shape": df_to_display.shape,
                "columns": df_to_display.columns.tolist()
            })
        else:
            return YAMLStringSerializer.serialize({
                "message": "Here is the data for the user",
                "cache_key": data_key,
                "data": json.loads(result_json)
            })

    @agentc_tool()
    async def save_dataframe_to_excel(
        self,
        context: 'InteractionContext',
        workspace_name: str = 'project',
        file_path: Optional[str] = None
    ) -> str:
        """
        Save the current DataFrame to an excel file in the specified workspace.
        
        Args:
            workspace_name: The name of the workspace to save the DataFrame to (default: "project")
            file_path: Relative file path and filename to save the DataFrame to. If not provided, will store timestamped file in workspace root
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        dataframe = self._get_dataframe(context)
        if dataframe is None or dataframe.empty:
            return YAMLStringSerializer.serialize({"error": "No DataFrame is loaded or it is empty. Please load data first before attempting to save."})

        if file_path is None:
            file_path = f"{self.DEFAULT_DATA_FOLDER}/dataframe_data{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"

        # Create file name, location
        file_name = ensure_file_extension(file_path, 'xlsx')
        unc_path = create_unc_path(workspace_name, file_path)

        try:
            from ...helpers.dataframe_in_memory import create_excel_in_memory
            excel_buffer = create_excel_in_memory(dataframe)
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nExcel export requires openpyxl to be installed"
            )
            return YAMLStringSerializer.serialize({"error": "openpyxl required for Excel export"})

        try:
            w_path = WorkspacePath(unc_path, context)
            if w_path.error_message is not None:
                return YAMLStringSerializer.serialize({"error": w_path.error_message})

            await w_path.workspace.write_bytes(w_path.path, 'write', excel_buffer.getvalue())
            
            os_path = w_path.os_path(False)
            self.logger.info(f'Saved data to workspace: {unc_path}')
            
            await context.render_media(
                content_type="text/html",
                content=get_file_html(
                    os_path=os_path,
                    unc_path=unc_path,
                    additional_html="Dataframe saved to excel."
                ),
                sent_by_class=self.__class__.__name__,
                sent_by_function='save_dataframe_to_excel'
            )

            return YAMLStringSerializer.serialize({
                'file_name': file_name,
                'workspace_name': workspace_name,
                'user_message': 'Saved data to workspace.'
            })
        except Exception as e:
            self.logger.error(f'Error saving to Excel: {e}')
            return YAMLStringSerializer.serialize({"error": f"Error saving to Excel: {str(e)}"})

    @agentc_tool()
    async def ydata_profile_analysis(
        self,
        context: 'InteractionContext',
        minimal: bool = False,
        explorative: bool = False,
        save_json: bool = False,
        workspace_name: str = 'project',
        file_path: Optional[str] = None
    ) -> str:
        """
        Perform ydata profiling analysis on the current DataFrame and save results as HTML/JSON.
        
        Args:
            minimal: If True, generate a minimal report. If False, generate a full report (default: False)
            explorative: If True, generate an explorative report (default: False)
            save_json: If True, save a JSON file in addition to an HTML report (default: False)
            workspace_name: The name of the workspace to save the HTML report to (default: "project")
            file_path: Relative folder path and file name to save report results. If not provided, timestamped file will be saved
        """
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nIn order to use the dataframe tool, pandas must be installed on the system"
            )
            return YAMLStringSerializer.serialize({"error": "pandas library not available"})

        dataframe = self._get_dataframe(context)
        if dataframe is None or dataframe.empty:
            return YAMLStringSerializer.serialize({"error": "No DataFrame is loaded or it is empty. Please load data first before performing ydata profiling."})

        if file_path is None:
            file_path = f"{self.DEFAULT_DATA_FOLDER}/ydata_profile_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"

        try:
            from ydata_profiling import ProfileReport
        except ImportError:
            await context.send_tool_error(
                self.name,
                ":::warning\nydata profiling requires ydata-profiling to be installed"
            )
            return YAMLStringSerializer.serialize({"error": "ydata-profiling not available"})

        try:
            profile = ProfileReport(dataframe, minimal=minimal, explorative=explorative)
            
            html_content = profile.to_html()

            # Create file name, location
            file_path = ensure_file_extension(file_path, 'html')
            unc_path = create_unc_path(workspace_name, file_path)
            
            w_path = WorkspacePath(unc_path, context)
            if w_path.error_message is not None:
                return YAMLStringSerializer.serialize({"error": w_path.error_message})

            await w_path.workspace.write(w_path.path, 'write', html_content)
            os_path = w_path.os_path(False)

            await context.render_media(
                content_type="text/html",
                content=get_file_html(
                    os_path=os_path,
                    unc_path=unc_path,
                    additional_html="YData Profile Analysis Saved"
                ),
                sent_by_class=self.__class__.__name__,
                sent_by_function='ydata_profile_analysis'
            )

            result = {
                "message": "ydata profiling analysis completed.",
                "html_file": unc_path
            }

            if save_json:
                json_content = profile.to_json()
                json_file_path = file_path.replace('.html', '.json')
                json_unc_path = create_unc_path(workspace_name, json_file_path)
                
                json_w_path = WorkspacePath(json_unc_path, context)
                if json_w_path.error_message is not None:
                    return YAMLStringSerializer.serialize({"error": json_w_path.error_message})

                await json_w_path.workspace.write(json_w_path.path, 'write', json_content)
                result["json_file"] = json_unc_path

            return YAMLStringSerializer.serialize(result)

        except Exception as e:
            self.logger.error(f'Error performing ydata profiling analysis: {str(e)}')
            return YAMLStringSerializer.serialize({"error": f"Error performing ydata profiling analysis: {str(e)}"})

