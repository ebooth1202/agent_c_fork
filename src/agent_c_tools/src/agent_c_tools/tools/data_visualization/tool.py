import base64
import io
from typing import Dict, Optional, List, Any, TYPE_CHECKING
import logging

from agent_c.tools import Toolset, agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from agent_c.util.logging_utils import LoggingManager

if TYPE_CHECKING:
    import pandas as pd
    import matplotlib.pyplot as plt
    from matplotlib.figure import Figure
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from ...helpers.path_helper import create_unc_path, os_file_system_path


class DataVisualizationTools(Toolset):
    """
    Enables your agent to create professional charts and graphs from your data, including bar charts, line plots,
    scatter plots, histograms, heatmaps, and more. Your agent can visualize relationships, trends, and patterns
    in your data to help you understand and present your information clearly.
    """
    
    dependencies = [
        DependencySpec(package="numpy", spec=">=1.20.0"),
        DependencySpec(package="pandas", spec=">=2.0.0"),
        DependencySpec(package="matplotlib", spec=">=3.5.0"),
        DependencySpec(package="seaborn", spec=">=0.12.0"),
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='data_visualization')
        logging_manager = LoggingManager(self.__class__.__name__)
        self.logger = logging_manager.get_logger()

    async def _load_data(
        self, 
        context: 'InteractionContext',
        in_memory_or_cache: str, 
        data_key: Optional[str] = None
    ) -> 'pd.DataFrame':
        """Load data from memory or cache."""
        try:
            import pandas as pd
        except ImportError:
            await context.send_tool_error(
                self.name,
                "> [!WARNING]\n> To use data visualization tools, pandas must be installed."
            )
            raise ValueError("pandas is required")

        if in_memory_or_cache == 'memory':
            dataframe_tool = self.get_dependency('DataframeTools', context)
            if not dataframe_tool:
                raise ValueError("DataframeTools not available")
            
            df = dataframe_tool.dataframe
            if df is None:
                self.logger.error("No data available in memory. Please load data first.")
                raise ValueError("No data available in memory. Please load data first.")
                
        elif in_memory_or_cache == 'cache':
            if data_key is None:
                self.logger.error("data_key must be provided when loading from cache")
                raise ValueError("data_key must be provided when loading from cache")

            data = context.tool_cache.get(data_key)
            if data is None:
                self.logger.error(f"No data found in tool_cache for key: {data_key}")
                raise ValueError(f"No data found in tool_cache for key: {data_key}")

            if isinstance(data, bytes):
                df = pd.read_parquet(io.BytesIO(data))
            elif isinstance(data, dict):
                df = pd.DataFrame(data)
            else:
                self.logger.error(f"Unknown data format in tool_cache for key: {data_key}")
                raise ValueError(f"Unknown data format in tool_cache for key: {data_key}")
        else:
            self.logger.error("Invalid value for in_memory_or_cache. Must be 'memory' or 'cache'.")
            raise ValueError("Invalid value for in_memory_or_cache. Must be 'memory' or 'cache'.")
            
        self.logger.info(f"Data loaded successfully with shape: {df.shape}")
        return df

    async def _save_plot(
        self,
        context: 'InteractionContext',
        fig: 'Figure',
        output_filename: str,
        workspace_name: str = 'project',
        file_path: str = 'plots'
    ) -> Dict[str, str]:
        """Save plot to workspace and render to user."""
        from ...helpers.path_helper import create_unc_path, os_file_system_path
        
        workspace_tool = self.get_dependency('WorkspaceTools', context)
        if not workspace_tool:
            raise ValueError("WorkspaceTools not available")

        full_path = f"{file_path}/{output_filename}" if file_path else output_filename
        unc_path = create_unc_path(workspace_name, full_path)

        buffer = io.BytesIO()
        fig.savefig(buffer, format='png', dpi=300)
        buffer.seek(0)

        data = buffer.getvalue()
        unc_path = await workspace_tool.internal_write_bytes(path=unc_path, data=data, mode="write")
        os_path = os_file_system_path(workspace_tool, unc_path)

        content_base64 = base64.b64encode(data).decode('utf-8')

        await context.render_media(
            sent_by_class=self.__class__.__name__,
            sent_by_function='save_plot',
            content_type="image/png",
            content=content_base64,
            content_bytes=data,
        )

        self.logger.info(f"Plot created and saved as {os_path}")
        return {"message": f"Plot created and saved as {unc_path}."}

    @staticmethod
    def _format_large_number(value, pos):
        """Format large numbers for axis labels."""
        if value >= 1e9:
            return f'{value / 1e9:.1f}B'
        elif value >= 1e6:
            return f'{value / 1e6:.1f}M'
        elif value >= 1e3:
            return f'{value / 1e3:.0f}K'
        else:
            return f'{value:.0f}'

    def _setup_date_axis(
        self, 
        ax, 
        df: 'pd.DataFrame', 
        x_column: str, 
        x_date_format: Optional[str] = None, 
        x_date_locator: str = 'auto'
    ) -> None:
        """Configure date formatting on axis."""
        try:
            import pandas as pd
            import matplotlib.dates as mdates
            import matplotlib.pyplot as plt
            
            df[x_column] = pd.to_datetime(df[x_column])
        except ValueError as e:
            self.logger.error(f"Failed to parse dates in x-axis column: {str(e)}")
            raise ValueError(f"Failed to parse dates in x-axis column: {str(e)}")

        if x_date_format:
            date_formatter = mdates.DateFormatter(x_date_format)
        else:
            date_formatter = mdates.AutoDateFormatter(mdates.AutoDateLocator())

        ax.xaxis.set_major_formatter(date_formatter)

        locator_map = {
            'auto': mdates.AutoDateLocator(),
            'day': mdates.DayLocator(),
            'week': mdates.WeekdayLocator(),
            'month': mdates.MonthLocator(),
            'year': mdates.YearLocator()
        }
        ax.xaxis.set_major_locator(locator_map.get(x_date_locator, mdates.AutoDateLocator()))

        plt.xticks(rotation=45)
        ax.figure.autofmt_xdate()
        self.logger.info(
            f"Date axis for {x_column} set up successfully with format: {x_date_format} "
            f"and locator: {x_date_locator}"
        )

    @agentc_tool()
    async def create_bar_chart(
        self,
        context: 'InteractionContext',
        in_memory_or_cache: str,
        output_filename: str,
        x_column: str,
        y_columns: List[str],
        data_key: Optional[str] = None,
        workspace_name: str = 'project',
        title: Optional[str] = None,
        x_label: Optional[str] = None,
        y_label: Optional[str] = None,
        secondary_y: Optional[List[str]] = None,
        show_data_labels: bool = False,
        x_date_format: Optional[str] = '%Y-%m-%d',
        x_date_locator: str = 'auto'
    ) -> Dict[str, str]:
        """
        Create a bar chart with 1 to n bars.

        Args:
            in_memory_or_cache: Source of data - 'memory' or 'cache'
            output_filename: Name for the output file
            x_column: Column name for x-axis values
            y_columns: List of column names for y-axis values
            data_key: Key for cached data (required if using 'cache')
            workspace_name: Target workspace name (default: 'project')
            title: Chart title
            x_label: Label for x-axis
            y_label: Label for y-axis
            secondary_y: List of columns to plot on secondary y-axis
            show_data_labels: Whether to show value labels on bars
            x_date_format: Date format string for x-axis if dates
            x_date_locator: Date locator type - 'auto', 'day', 'week', 'month', 'year'
        """
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            import pandas as pd
            from matplotlib.ticker import FuncFormatter
        except ImportError:
            await context.send_tool_error(
                self.name,
                "> [!WARNING]\n> Required visualization libraries not installed."
            )
            return {"error": "Required visualization libraries not installed"}

        self.logger.info(f"Creating bar chart for {y_columns}")
        
        try:
            df = await self._load_data(context, in_memory_or_cache, data_key)
            plt.figure(figsize=(12, 6))
            sns.set_style("whitegrid")

            secondary_y = secondary_y or []

            # Check if x_column is a date
            is_date_axis = False
            try:
                df[x_column] = pd.to_datetime(df[x_column])
                is_date_axis = True
            except ValueError:
                self.logger.debug(f"Column {x_column} is not a date column.")

            # Melt the dataframe for seaborn
            df_melted = df.melt(
                id_vars=[x_column], 
                value_vars=y_columns, 
                var_name='Variable', 
                value_name='Value'
            )

            # Create the main plot
            ax = sns.barplot(x=x_column, y='Value', hue='Variable', data=df_melted)

            # Handle secondary y-axis
            if secondary_y:
                ax2 = ax.twinx()
                df_secondary = df_melted[df_melted['Variable'].isin(secondary_y)]
                sns.barplot(x=x_column, y='Value', hue='Variable', data=df_secondary, ax=ax2, alpha=0.5)
                ax2.grid(False)
                ax2.yaxis.set_major_formatter(FuncFormatter(self._format_large_number))

            ax.yaxis.set_major_formatter(FuncFormatter(self._format_large_number))

            # Set labels and title
            plt.xlabel(x_label or x_column)
            ax.set_ylabel(y_label or ', '.join([col for col in y_columns if col not in secondary_y]))
            if secondary_y:
                ax2.set_ylabel(', '.join(secondary_y))
            plt.title(title or f'Bar Chart of {", ".join(y_columns)} by {x_column}')

            # Handle date axis
            if is_date_axis:
                self._setup_date_axis(ax, df, x_column, x_date_format, x_date_locator)
            else:
                plt.xticks(rotation=45, ha='right')

            # Add data labels if requested
            if show_data_labels:
                for p in ax.patches:
                    height = p.get_height()
                    ax.annotate(
                        self._format_large_number(height, 0),
                        (p.get_x() + p.get_width() / 2., height),
                        ha='center', va='bottom',
                        xytext=(0, 5), textcoords='offset points'
                    )

            # Adjust legend
            handles, labels = ax.get_legend_handles_labels()
            if secondary_y:
                handles2, labels2 = ax2.get_legend_handles_labels()
                handles += handles2
                labels += labels2
            plt.legend(handles, labels, loc='upper left', bbox_to_anchor=(1, 1))

            plt.tight_layout()

            result = await self._save_plot(
                context, 
                plt.gcf(), 
                output_filename, 
                workspace_name
            )
            self.logger.info(f"Bar chart created and saved successfully")
            return result
            
        except Exception as e:
            self.logger.error(f"Error creating bar chart: {str(e)}")
            return {"error": f"Error creating bar chart: {str(e)}"}

    @agentc_tool()
    async def create_line_chart(
        self,
        context: 'InteractionContext',
        in_memory_or_cache: str,
        output_filename: str,
        x_column: str,
        y_columns: List[str],
        data_key: Optional[str] = None,
        workspace_name: str = 'project',
        title: Optional[str] = None,
        x_label: Optional[str] = None,
        y_label: Optional[str] = None,
        secondary_y: Optional[List[str]] = None,
        show_markers: bool = False,
        x_date_format: Optional[str] = '%Y-%m-%d',
        x_date_locator: str = 'auto'
    ) -> Dict[str, str]:
        """
        Create a line chart with 1 to n lines.

        Args:
            in_memory_or_cache: Source of data - 'memory' or 'cache'
            output_filename: Name for the output file
            x_column: Column name for x-axis values
            y_columns: List of column names for y-axis values
            data_key: Key for cached data (required if using 'cache')
            workspace_name: Target workspace name (default: 'project')
            title: Chart title
            x_label: Label for x-axis
            y_label: Label for y-axis
            secondary_y: List of columns to plot on secondary y-axis
            show_markers: Whether to show markers on line points
            x_date_format: Date format string for x-axis if dates
            x_date_locator: Date locator type - 'auto', 'day', 'week', 'month', 'year'
        """
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            import pandas as pd
            from matplotlib.ticker import FuncFormatter
        except ImportError:
            await context.send_tool_error(
                self.name,
                "> [!WARNING]\n> Required visualization libraries not installed."
            )
            return {"error": "Required visualization libraries not installed"}

        self.logger.info(f"Creating line chart for {y_columns}")

        try:
            df = await self._load_data(context, in_memory_or_cache, data_key)
            plt.figure(figsize=(12, 6))
            sns.set_style("whitegrid")

            secondary_y = secondary_y or []

            # Check if x_column is a date
            is_date_axis = False
            try:
                df[x_column] = pd.to_datetime(df[x_column])
                is_date_axis = True
            except ValueError:
                self.logger.debug(f"Column {x_column} is not a date column.")

            # Create the main plot
            ax = plt.gca()
            for column in y_columns:
                if column not in secondary_y:
                    ax.plot(
                        df[x_column], 
                        df[column], 
                        marker='o' if show_markers else None, 
                        label=column
                    )

            # Handle secondary y-axis
            if secondary_y:
                ax2 = ax.twinx()
                for column in secondary_y:
                    ax2.plot(
                        df[x_column], 
                        df[column], 
                        marker='s' if show_markers else None, 
                        label=column,
                        linestyle='--'
                    )
                ax2.grid(False)
                ax2.yaxis.set_major_formatter(FuncFormatter(self._format_large_number))

            ax.yaxis.set_major_formatter(FuncFormatter(self._format_large_number))

            # Set labels and title
            plt.xlabel(x_label or x_column)
            ax.set_ylabel(y_label or ', '.join([col for col in y_columns if col not in secondary_y]))
            if secondary_y:
                ax2.set_ylabel(', '.join(secondary_y))
            plt.title(title or f'Line Chart of {", ".join(y_columns)} by {x_column}')

            # Handle date axis
            if is_date_axis:
                self._setup_date_axis(ax, df, x_column, x_date_format, x_date_locator)
            else:
                plt.xticks(rotation=45, ha='right')

            # Adjust legend
            handles, labels = ax.get_legend_handles_labels()
            if secondary_y:
                handles2, labels2 = ax2.get_legend_handles_labels()
                handles += handles2
                labels += labels2
            plt.legend(handles, labels, loc='upper left', bbox_to_anchor=(1, 1))

            plt.tight_layout()

            result = await self._save_plot(
                context, 
                plt.gcf(), 
                output_filename, 
                workspace_name
            )
            self.logger.info(f"Line chart created and saved successfully")
            return result
            
        except Exception as e:
            self.logger.error(f"Error creating line chart: {str(e)}")
            return {"error": f"Error creating line chart: {str(e)}"}

    @agentc_tool()
    async def create_pie_chart(
        self,
        context: 'InteractionContext',
        in_memory_or_cache: str,
        output_filename: str,
        value_column: str,
        label_column: str,
        data_key: Optional[str] = None,
        workspace_name: str = 'project',
        title: Optional[str] = None,
        sort_values: bool = True,
        show_percentages: bool = True
    ) -> Dict[str, str]:
        """
        Create a pie chart with one value column and one label column.

        Args:
            in_memory_or_cache: Source of data - 'memory' or 'cache'
            output_filename: Name for the output file
            value_column: Column name for slice values
            label_column: Column name for slice labels
            data_key: Key for cached data (required if using 'cache')
            workspace_name: Target workspace name (default: 'project')
            title: Chart title
            sort_values: Whether to sort slices by value
            show_percentages: Whether to show percentage labels on slices
        """
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
        except ImportError:
            await context.send_tool_error(
                self.name,
                "> [!WARNING]\n> Required visualization libraries not installed."
            )
            return {"error": "Required visualization libraries not installed"}

        self.logger.info(f"Creating pie chart for {value_column} by {label_column}")
        
        try:
            df = await self._load_data(context, in_memory_or_cache, data_key)
            plt.figure(figsize=(12, 8))
            sns.set_style("whitegrid")

            # Prepare the data
            data = df[[label_column, value_column]].copy()
            if sort_values:
                data = data.sort_values(by=value_column, ascending=False)

            values = data[value_column]
            labels = data[label_column]

            # Create the pie chart
            ax = plt.gca()
            autopct = '%1.1f%%' if show_percentages else None
            wedges, texts, autotexts = ax.pie(
                values, 
                labels=labels, 
                autopct=autopct, 
                startangle=90
            )

            # Enhance the appearance
            plt.setp(autotexts, size=8, weight="bold")
            plt.setp(texts, size=10)

            plt.title(title or f'Pie Chart of {value_column} by {label_column}')

            # Add a legend
            plt.legend(
                wedges, 
                labels,
                title="Categories",
                loc="center left",
                bbox_to_anchor=(1, 0, 0.5, 1)
            )

            ax.axis('equal')
            plt.tight_layout()

            result = await self._save_plot(
                context, 
                plt.gcf(), 
                output_filename, 
                workspace_name
            )
            self.logger.info(f"Pie chart created and saved successfully")
            return result
            
        except Exception as e:
            self.logger.error(f"Error creating pie chart: {str(e)}")
            return {"error": f"Error creating pie chart: {str(e)}"}

    @agentc_tool()
    async def create_histogram_plot(
        self,
        context: 'InteractionContext',
        in_memory_or_cache: str,
        output_filename: str,
        columns: List[str],
        data_key: Optional[str] = None,
        workspace_name: str = 'project',
        title: Optional[str] = None,
        bins: int = 30,
        kde: bool = False,
        figsize: Optional[List[float]] = None
    ) -> Dict[str, Any]:
        """
        Create a histogram plot for 1 to n columns using separate subplots.

        Args:
            in_memory_or_cache: Source of data - 'memory' or 'cache'
            output_filename: Name for the output file
            columns: List of column names to create histograms for
            data_key: Key for cached data (required if using 'cache')
            workspace_name: Target workspace name (default: 'project')
            title: Chart title
            bins: Number of bins for histogram
            kde: Whether to overlay kernel density estimate
            figsize: Figure size as [width, height]
        """
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            import numpy as np
        except ImportError:
            await context.send_tool_error(
                self.name,
                "> [!WARNING]\n> Required visualization libraries not installed."
            )
            return {"error": "Required visualization libraries not installed"}

        self.logger.info(f"Creating histogram plot for {columns}")
        
        try:
            df = await self._load_data(context, in_memory_or_cache, data_key)

            # Calculate number of rows and columns for subplots
            n_plots = len(columns)
            n_rows = (n_plots + 1) // 2
            n_cols = min(n_plots, 2)

            if figsize is None:
                figsize = [12, 6 * n_rows]
                
            fig, axes = plt.subplots(n_rows, n_cols, figsize=tuple(figsize))
            if n_plots == 1:
                axes = np.array([axes])
            axes = axes.flatten()

            sns.set_style("whitegrid")
            colors = plt.cm.tab10(np.linspace(0, 1, n_plots))

            bin_info_dict = {}

            for i, column in enumerate(columns):
                ax = axes[i]
                sns.histplot(data=df, x=column, bins=bins, kde=kde, ax=ax, color=colors[i])

                counts, bin_edges = np.histogram(df[column], bins=bins)
                bin_info = [
                    {
                        "bin_range": f"{bin_edges[j]:.2f}-{bin_edges[j + 1]:.2f}", 
                        "count": int(count)
                    }
                    for j, count in enumerate(counts)
                ]
                bin_info_dict[column] = bin_info

                ax.set_title(column)
                ax.set_xlabel('Value')
                ax.set_ylabel('Frequency')

            # Remove any unused subplots
            for i in range(n_plots, len(axes)):
                fig.delaxes(axes[i])

            plt.tight_layout()
            fig.suptitle(title or 'Multi-Column Histogram Plot', fontsize=16, y=1.02)

            result = await self._save_plot(context, fig, output_filename, workspace_name)
            result['bin_info'] = bin_info_dict
            
            self.logger.info(f"Histogram plot created and saved successfully")
            return result
            
        except Exception as e:
            self.logger.error(f"Error creating histogram plot: {str(e)}")
            return {"error": f"Error creating histogram plot: {str(e)}"}

    @agentc_tool()
    async def create_box_plot(
        self,
        context: 'InteractionContext',
        in_memory_or_cache: str,
        output_filename: str,
        y_column: str,
        data_key: Optional[str] = None,
        workspace_name: str = 'project',
        x_column: Optional[str] = None,
        title: Optional[str] = None,
        x_label: Optional[str] = None,
        y_label: Optional[str] = None
    ) -> Dict[str, str]:
        """
        Create a box plot to visualize the distribution of a numeric dataset across different categories.

        Args:
            in_memory_or_cache: Source of data - 'memory' or 'cache'
            output_filename: Name for the output file
            y_column: Numeric column to plot
            data_key: Key for cached data (required if using 'cache')
            workspace_name: Target workspace name (default: 'project')
            x_column: Optional categorical column for grouping
            title: Chart title
            x_label: Label for x-axis
            y_label: Label for y-axis
        """
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            from matplotlib.ticker import FuncFormatter
        except ImportError:
            await context.send_tool_error(
                self.name,
                "> [!WARNING]\n> Required visualization libraries not installed."
            )
            return {"error": "Required visualization libraries not installed"}

        self.logger.info(f"Creating box plot for {y_column}")
        
        try:
            df = await self._load_data(context, in_memory_or_cache, data_key)
            plt.figure(figsize=(12, 6))
            sns.set_style("whitegrid")

            # Create the box plot
            if x_column:
                ax = sns.boxplot(x=x_column, y=y_column, data=df)
            else:
                ax = sns.boxplot(y=y_column, data=df)

            ax.yaxis.set_major_formatter(FuncFormatter(self._format_large_number))

            # Set labels and title
            if x_column:
                plt.xlabel(x_label or x_column)
            plt.ylabel(y_label or y_column)
            plt.title(title or f'Box Plot of {y_column}')

            plt.tight_layout()

            result = await self._save_plot(
                context, 
                plt.gcf(), 
                output_filename, 
                workspace_name
            )
            self.logger.info(f"Box plot created and saved successfully")
            return result
            
        except Exception as e:
            self.logger.error(f"Error creating box plot: {str(e)}")
            return {"error": f"Error creating box plot: {str(e)}"}

    @agentc_tool()
    async def create_scatter_plot(
        self,
        context: 'InteractionContext',
        in_memory_or_cache: str,
        output_filename: str,
        x_column: str,
        y_column: str,
        data_key: Optional[str] = None,
        workspace_name: str = 'project',
        title: Optional[str] = None,
        x_label: Optional[str] = None,
        y_label: Optional[str] = None,
        include_regression_line: bool = False,
        regression_order: int = 1
    ) -> Dict[str, str]:
        """
        Create a scatter plot to visualize the relationship between two numeric variables.

        Args:
            in_memory_or_cache: Source of data - 'memory' or 'cache'
            output_filename: Name for the output file
            x_column: Column name for x-axis values
            y_column: Column name for y-axis values
            data_key: Key for cached data (required if using 'cache')
            workspace_name: Target workspace name (default: 'project')
            title: Chart title
            x_label: Label for x-axis
            y_label: Label for y-axis
            include_regression_line: Whether to add a regression line
            regression_order: Polynomial order for regression (1=linear)
        """
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            from matplotlib.ticker import FuncFormatter
        except ImportError:
            await context.send_tool_error(
                self.name,
                "> [!WARNING]\n> Required visualization libraries not installed."
            )
            return {"error": "Required visualization libraries not installed"}

        self.logger.info(f"Creating scatter plot for {y_column} vs {x_column}")
        
        try:
            df = await self._load_data(context, in_memory_or_cache, data_key)
            plt.figure(figsize=(12, 6))
            sns.set_style("whitegrid")

            # Create the scatter plot
            if include_regression_line:
                ax = sns.lmplot(
                    x=x_column, 
                    y=y_column, 
                    data=df, 
                    order=regression_order, 
                    aspect=2
                )
                ax.set_axis_labels(x_label or x_column, y_label or y_column)
                plt.title(
                    title or 
                    f'Scatter Plot of {y_column} vs {x_column} with Regression Line'
                )
            else:
                ax = sns.scatterplot(x=x_column, y=y_column, data=df)
                plt.xlabel(x_label or x_column)
                plt.ylabel(y_label or y_column)
                plt.title(title or f'Scatter Plot of {y_column} vs {x_column}')

            plt.gca().yaxis.set_major_formatter(FuncFormatter(self._format_large_number))
            plt.tight_layout()

            result = await self._save_plot(
                context, 
                plt.gcf(), 
                output_filename, 
                workspace_name
            )
            self.logger.info(f"Scatter plot created and saved successfully")
            return result
            
        except Exception as e:
            self.logger.error(f"Error creating scatter plot: {str(e)}")
            return {"error": f"Error creating scatter plot: {str(e)}"}

    @agentc_tool()
    async def create_violin_plot(
        self,
        context: 'InteractionContext',
        in_memory_or_cache: str,
        output_filename: str,
        x_column: str,
        y_columns: List[str],
        data_key: Optional[str] = None,
        workspace_name: str = 'project',
        title: Optional[str] = None,
        x_label: Optional[str] = None,
        y_label: Optional[str] = None,
        split: bool = False
    ) -> Dict[str, str]:
        """
        Create a violin plot to visualize the distribution of numeric variables.

        Args:
            in_memory_or_cache: Source of data - 'memory' or 'cache'
            output_filename: Name for the output file
            x_column: Column name for x-axis categories
            y_columns: List of numeric columns to plot (minimum 2)
            data_key: Key for cached data (required if using 'cache')
            workspace_name: Target workspace name (default: 'project')
            title: Chart title
            x_label: Label for x-axis
            y_label: Label for y-axis
            split: Whether to split violins by hue
        """
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
            from matplotlib.ticker import FuncFormatter
        except ImportError:
            await context.send_tool_error(
                self.name,
                "> [!WARNING]\n> Required visualization libraries not installed."
            )
            return {"error": "Required visualization libraries not installed"}

        self.logger.info(f"Creating violin plot for {y_columns}")
        
        try:
            df = await self._load_data(context, in_memory_or_cache, data_key)
            plt.figure(figsize=(12, 6))
            sns.set_style("whitegrid")

            # Melt the dataframe for seaborn
            df_melted = df.melt(
                id_vars=[x_column], 
                value_vars=y_columns, 
                var_name='Variable', 
                value_name='Value'
            )

            # Create the violin plot
            ax = sns.violinplot(x=x_column, y='Value', hue='Variable', data=df_melted, split=split)
            ax.yaxis.set_major_formatter(FuncFormatter(self._format_large_number))

            # Set labels and title
            plt.xlabel(x_label or x_column)
            plt.ylabel(y_label or 'Value')
            plt.title(title or f'Violin Plot of {", ".join(y_columns)} by {x_column}')

            plt.tight_layout()

            result = await self._save_plot(
                context, 
                plt.gcf(), 
                output_filename, 
                workspace_name
            )
            self.logger.info(f"Violin plot created and saved successfully")
            return result
            
        except Exception as e:
            self.logger.error(f"Error creating violin plot: {str(e)}")
            return {"error": f"Error creating violin plot: {str(e)}"}

    @agentc_tool()
    async def create_heatmap(
        self,
        context: 'InteractionContext',
        in_memory_or_cache: str,
        output_filename: str,
        columns: List[str],
        data_key: Optional[str] = None,
        workspace_name: str = 'project',
        title: Optional[str] = None,
        annot: bool = True,
        cmap: str = 'coolwarm',
        figsize: Optional[List[float]] = None
    ) -> Dict[str, str]:
        """
        Create a heatmap to visualize the correlation matrix of data.

        Args:
            in_memory_or_cache: Source of data - 'memory' or 'cache'
            output_filename: Name for the output file
            columns: List of column names to include (minimum 2)
            data_key: Key for cached data (required if using 'cache')
            workspace_name: Target workspace name (default: 'project')
            title: Chart title
            annot: Whether to annotate cells with values
            cmap: Color map name
            figsize: Figure size as [width, height]
        """
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
        except ImportError:
            await context.send_tool_error(
                self.name,
                "> [!WARNING]\n> Required visualization libraries not installed."
            )
            return {"error": "Required visualization libraries not installed"}

        self.logger.info(f"Creating heatmap for {columns}")
        
        try:
            df = await self._load_data(context, in_memory_or_cache, data_key)

            if figsize is None:
                figsize = [10, 8]

            # Subset the DataFrame to the specified columns
            df_subset = df[columns]

            # Compute the correlation matrix
            correlation_matrix = df_subset.corr()

            # Create the heatmap plot
            plt.figure(figsize=tuple(figsize))
            sns.set_style("whitegrid")
            ax = sns.heatmap(correlation_matrix, annot=annot, cmap=cmap, fmt='.2f')

            plt.title(title or 'Heatmap of Correlation Matrix')
            plt.tight_layout()

            result = await self._save_plot(
                context, 
                plt.gcf(), 
                output_filename, 
                workspace_name
            )
            self.logger.info(f"Heatmap created and saved successfully")
            return result
            
        except Exception as e:
            self.logger.error(f"Error creating heatmap: {str(e)}")
            return {"error": f"Error creating heatmap: {str(e)}"}

    @agentc_tool()
    async def create_pairplot(
        self,
        context: 'InteractionContext',
        in_memory_or_cache: str,
        output_filename: str,
        columns: List[str],
        data_key: Optional[str] = None,
        workspace_name: str = 'project',
        title: Optional[str] = None,
        hue: Optional[str] = None,
        diag_kind: str = 'kde',
        plot_kind: str = 'scatter',
        figsize: Optional[List[float]] = None
    ) -> Dict[str, str]:
        """
        Create a pair plot to visualize pairwise relationships in a dataset.

        Args:
            in_memory_or_cache: Source of data - 'memory' or 'cache'
            output_filename: Name for the output file
            columns: List of column names to include (minimum 2)
            data_key: Key for cached data (required if using 'cache')
            workspace_name: Target workspace name (default: 'project')
            title: Chart title
            hue: Column name for color encoding
            diag_kind: Type of plot for diagonal - 'hist' or 'kde'
            plot_kind: Type of plot for off-diagonal - 'scatter' or 'reg'
            figsize: Figure size as [width, height]
        """
        try:
            import matplotlib.pyplot as plt
            import seaborn as sns
        except ImportError:
            await context.send_tool_error(
                self.name,
                "> [!WARNING]\n>  visualization libraries not installed."
            )
            return {"error": "Required visualization libraries not installed"}

        self.logger.info(f"Creating pair plot for {columns}")
        
        try:
            df = await self._load_data(context, in_memory_or_cache, data_key)

            if figsize is None:
                figsize = [10, 8]

            # Subset the DataFrame to the specified columns
            df_subset = df[columns]

            # Create the pair plot
            plt.figure(figsize=tuple(figsize))
            sns.set_style("whitegrid")
            pairplot = sns.pairplot(
                df_subset, 
                hue=hue, 
                diag_kind=diag_kind, 
                kind=plot_kind,
                height=figsize[0] / len(columns)
            )

            pairplot.fig.suptitle(
                title or 'Pairwise Plot of Selected Columns', 
                y=1.02
            )

            plt.tight_layout()

            result = await self._save_plot(
                context, 
                pairplot.fig, 
                output_filename, 
                workspace_name
            )
            self.logger.info(f"Pair plot created and saved successfully")
            return result
            
        except Exception as e:
            self.logger.error(f"Error creating pair plot: {str(e)}")
            return {"error": f"Error creating pair plot: {str(e)}"}
