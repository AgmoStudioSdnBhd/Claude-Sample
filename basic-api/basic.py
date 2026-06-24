import anthropic
from dotenv import load_dotenv

# Load .env file variable
# ANTHROPIC_BASE_URL=...
# ANTHROPIC_AUTH_TOKEN=...
load_dotenv()

# or manually set the base url and api key
# client = anthropic.Anthropic(api_key="...", base_url="...")
client = anthropic.Anthropic()

message = client.messages.create(
    model="ark-code-latest",
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "Hi?",
        }
    ],
)
print(message.content)

# [
#   TextBlock(
#       citations=None, 
#       text='Hello! How can I help you today?', 
#       type='text'
#   )
# ]