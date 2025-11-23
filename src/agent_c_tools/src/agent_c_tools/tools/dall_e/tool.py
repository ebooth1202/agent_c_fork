import re
import yaml
import base64

from typing import Literal, TYPE_CHECKING
from agent_c.tools.tool_source import ToolSource
from agent_c.tools.tool_decorator import agentc_tool

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class DallETools(ToolSource):
    """
    Enables your agent to create custom images and artwork using DALL-E 3 AI image generation.
    Your agent can generate high-quality images from text descriptions, helping you create visual content,
    illustrations, concept art, and custom graphics for any purpose.
    """
    name="dall_e_3"

    @agentc_tool()
    async def create_image(self, context: 'InteractionContext', prompt: str, quality: str = 'hd', ratio: str = 'square', style: str = 'vivid') -> str:
        """
        Generate an image based on a text prompt using DALL-E 3.

        Args:
            prompt (str): The text prompt describing the desired image.
            quality (str): The quality of the generated image. Options are 'hd' or 'standard'. Default is 'hd'.
            ratio (str): The aspect ratio of the image. Options are 'square', 'wide', or 'tall'. Default is 'square'.
            style (str): The style of the image. Options are 'vivid' or 'natural'. Default is 'vivid'.
        
        Returns:
            str: A message indicating the image has been generated and displayed.
        """

        if quality not in ['hd', 'standard']:
            quality = 'hd'

        if ratio not in ['square', 'wide', 'tall']:
            ratio = 'square'

        if style not in ['vivid', 'natural']:
            style = 'vivid'

        size: Literal['1024x1024', '1024x1792', '1792x1024'] = '1024x1024'

        if ratio == 'wide':
            size = '1792x1024'
        elif ratio == 'tall':
            size = '1024x1792'

        from openai import AsyncOpenAI
        from openai.types import ImagesResponse
        from agent_c.agent_runtimes.runtimes.gpt import GPTAgentRuntime

        response_format = "b64_json"

        await context.render_media_markdown(f"### Generating image from prompt:\n> {prompt}\n\n","DALL-E-3 Image Generation")

        cache = context.chat_user.tool_cache(self)
        client: AsyncOpenAI = cache.get("client", GPTAgentRuntime.client(context.env_provider))
        cache["client"] = client

        try:
            response: ImagesResponse = await client.images.generate(prompt=prompt, size=size, quality=quality, style=style,
                                                                    model='dall-e-3', user=context.chat_user.user_name,
                                                                    response_format=response_format)
        except Exception as e:
            await context.render_media_markdown(f"ERROR: {str(e)}", "DALL-E-3 Image Generation Error")
            return str(e)


        if len(response.data[0].revised_prompt) > 0:
            revised_prompt = f"\n### Notice DALL-E-3 revised your prompt to:\n> {response.data[0].revised_prompt}"
            await context.render_media_markdown(revised_prompt)
        else:
            revised_prompt = ''

        await self.handle_base64_response(context, response, prompt, quality, ratio, style, size)
        return f"Image generated, the client app has displayed it. Ask the user if they'd like to make any changes.{revised_prompt}"

    async def handle_base64_response(self, context: 'InteractionContext', response: 'ImagesResponse', prompt: str, quality: str, ratio: str, style: str, size: str, session_id: str = 'None'):
        base64_json: str = response.data[0].b64_json
        image_bytes: bytes = base64.b64decode(base64_json)
        # Replace spaces with underscores
        file_name = "dall_e_3_images/" + prompt.replace(' ', '_')[:200]

        # Remove disallowed characters
        file_name = re.sub(r'[<>:"/\\|?*]', '', file_name)
        file_name_test = file_name
        counter = 1
        workspace = context.chat_session.active_workspace
        while await workspace.path_exists(file_name_test + '.png'):
            file_name_test = file_name + f'_{counter}'
            counter += 1

        image_file_name = file_name_test + '.png'
        await workspace.write_bytes(image_file_name, 'write', image_bytes)
        await context.raise_render_media(content_type="image/png", name=image_file_name, content=base64_json)

        metadata = {
            'prompt': prompt,
            'revised_prompt': response.data[0].revised_prompt,
            'b64_json': base64_json,
            'quality': quality,
            'ratio': ratio,
            'style': style,
            'size': size,
            'model': 'dall-e-3'
        }
        json_file_name = file_name_test + '.json'
        await workspace.write(json_file_name, 'write',  yaml.dump(metadata, indent=4))

