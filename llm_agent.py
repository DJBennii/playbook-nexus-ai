from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import re
import os

# Initialize the model (assumes Ollama is running locally)
try:
    base_url = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
    llm = ChatOllama(model="llama3", temperature=0.1, base_url=base_url)
except Exception as e:
    # Fallback to a stub if Ollama isn't configured, though in a real scenario Ollama runs a service
    pass

SYSTEM_PROMPT = """You are an expert DevOps engineer and Ansible specialist.
The user will provide a natural language prompt. Your task is to generate a fully functioning Ansible playbook.
You should output the Ansible YAML playbook inside a markdown code block (```yaml ... ```) so it can be extracted.
Before or after the code block, provide a brief explanation of what the playbook does.
Make sure the playbook uses best practices (e.g., become: yes, meaningful task names, proper module usage).
"""

prompt_template = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", "{user_input}")
])

chain = prompt_template | llm | StrOutputParser()

def extract_yaml(text: str) -> str:
    """Extracts yaml from markdown code blocks."""
    yaml_match = re.search(r"```yaml\n(.*?)\n```", text, re.DOTALL)
    if yaml_match:
        return yaml_match.group(1).strip()
    return ""

def generate_playbook(user_input: str) -> dict:
    try:
        response_text = chain.invoke({"user_input": user_input})
        yaml_content = extract_yaml(response_text)
        
        # If the LLM didn't format it right, fallback to using the whole output as yaml (rare)
        if not yaml_content:
            # Let's see if there's any code block at all
            any_code_match = re.search(r"```(.*?)\n(.*?)```", response_text, re.DOTALL)
            if any_code_match:
                yaml_content = any_code_match.group(2).strip()
            else:
                yaml_content = "# Could not extract YAML from response.\n" + response_text

        return {
            "full_response": response_text,
            "playbook_yaml": yaml_content
        }
    except Exception as e:
        return {
            "full_response": f"Error connecting to Ollama: {str(e)}\n\nMake sure Ollama is running and the 'llama3' model is pulled.",
            "playbook_yaml": ""
        }
