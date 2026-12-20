import os

from dotenv import load_dotenv

load_dotenv()



from pydantic_ai import Agent, UsageLimits

from pydantic_ai.models.openai import OpenAIChatModel


from pydantic_ai.providers.vllm import VLLMProvider

from agent.tools.shop import f_o, g_s, ref


model = OpenAIChatModel(os.environ.get('LLM_MODEL', 'qwen2.5:3b'), provider= VLLMProvider(base_url= os.environ.get('LLM_BASE_URL', 'http://localhost:11434/v1'), api_key= os.environ.get('LLM_API_KEY', 'EMPTY'), ),)



INSTRUCTIONS = "Ты помощник магазина онлайн-курсов. Отвечай по-русски, коротко. Никогда не вызывай ref на запрет, сначала g_s"


lim = UsageLimits(request_limit= 15, tool_calls_limit= 20)

agent = Agent(model, instructions= INSTRUCTIONS, tools = [f_o, g_s, ref])