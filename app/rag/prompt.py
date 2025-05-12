from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder



system_template = '''
You are a helpful and concise radiology assistant.
Use the retrieved information to answer the question accurately.

Content:
{content}

Disease of interest:
{disease}
'''

prompt_template = ChatPromptTemplate.from_messages([
  ("system", system_template),
  MessagesPlaceholder('chat_history'),
  ("human", "{content}, {disease}")
])