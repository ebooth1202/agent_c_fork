from typing import TYPE_CHECKING
import logging
import markdown

from agent_c.tools import agentc_tool, Toolset

if TYPE_CHECKING:
    from agent_c.models import InteractionContext
    from ..workspace.tool import WorkspaceTools


class SarsTools(Toolset):
    """
    Suspicious Activity Report (SAR) analysis toolset for financial compliance.
    
    Provides specialized tools for analyzing suspicious financial transactions and generating
    Suspicious Activity Reports (SARs) for anti-money laundering (AML) compliance.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='sars', use_prefix=False)
        self.logger: logging.Logger = logging.getLogger(__name__)

    async def _read_workspace_file(
        self, 
        context: 'InteractionContext',
        workspace: str, 
        filename: str
    ) -> str:
        """
        Helper method to read a file from the workspace.

        Args:
            context: The interaction context
            workspace: The workspace name
            filename: The name of the file to read

        Returns:
            File contents or error message
        """
        workspace_tool = self.get_dependency_as(
            "WorkspaceTools",
            expected_type=type(None),  # We'll use duck typing
            context=context
        )
        
        if workspace_tool is None:
            return "Error: WorkspaceTools not available"

        unc_path = f"//{workspace}/{filename}"
        
        try:
            contents = await workspace_tool.read(path=unc_path, context=context)
            return contents
        except Exception as e:
            return f"Error reading file {filename}: {str(e)}"

    @agentc_tool()
    async def get_branch_referral(self, context: 'InteractionContext', workspace: str) -> str:
        """
        Retrieve the branch referral report for suspicious activity analysis.
        
        Use this to access the initial branch referral that triggered the SAR investigation.
        The report contains observations from branch staff about suspicious customer behavior.
        
        Args:
            workspace: The workspace where the branch referral report is located
        """
        contents = await self._read_workspace_file(context, workspace, "branch_referral.md")

        if not contents or contents.startswith("Error:"):
            return contents

        # Render the markdown for better readability
        await context.render_media_markdown(
            markdown.markdown(contents),
            sent_by_function="get_branch_referral"
        )

        return contents

    @agentc_tool()
    async def get_external_intelligence_referral(self, context: 'InteractionContext', workspace: str) -> str:
        """
        Access external intelligence reports related to the suspicious activity.
        
        Use this to retrieve intelligence from external sources such as law enforcement,
        regulatory bodies, or other financial institutions about the customer or transactions.
        
        Args:
            workspace: The workspace where the external intelligence report is located
        """
        contents = await self._read_workspace_file(context, workspace, "external_intelligence.md")

        if not contents or contents.startswith("Error:"):
            return contents

        # Render the markdown for better readability
        await context.render_media_markdown(
            markdown.markdown(contents),
            sent_by_function="get_external_intelligence_referral"
        )

        return contents

    @agentc_tool()
    async def get_scoring_rubric(self, context: 'InteractionContext', workspace: str) -> str:
        """
        Get the SAR scoring rubric for consistent evaluation of suspicious activity.
        
        Use this to access the standardized rubric for assessing the severity and
        risk level of suspicious transactions. The rubric helps ensure consistent
        evaluation across different cases.
        
        Args:
            workspace: The workspace where the SAR scoring rubric is located
        """
        return await self._read_workspace_file(context, workspace, "sar_scoring_rubric.md")

    @agentc_tool()
    async def get_transactions(self, context: 'InteractionContext', workspace: str) -> str:
        """
        Retrieve transaction data for evaluation in the SAR investigation.
        
        Use this to access the detailed transaction history that triggered the alert.
        The data includes transaction amounts, dates, counterparties, and patterns.
        
        Args:
            workspace: The workspace where the transaction alert data is located
        """
        return await self._read_workspace_file(context, workspace, "transactions_alert.json")

    @agentc_tool()
    async def get_cdd_report(self, context: 'InteractionContext', workspace: str) -> str:
        """
        Access the Customer Due Diligence (CDD) report for background information.
        
        Use this to retrieve comprehensive customer information including identity verification,
        business activities, source of funds, and risk profile. The CDD report is essential
        for understanding the customer's legitimate business purposes.
        
        Args:
            workspace: The workspace where the CDD report is located
        """
        return await self._read_workspace_file(context, workspace, "cdd_report.json")
