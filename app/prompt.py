from langchain_core.prompts import (
  ChatPromptTemplate,
  SystemMessagePromptTemplate,
  HumanMessagePromptTemplate,
  MessagesPlaceholder
)


system_template1 = '''
using this content {content},
and this disease type : {disease}
'''

system_template = '''
using this content {content},
and this disease type : {disease}
'''

prompt_template = ChatPromptTemplate.from_messages([
  SystemMessagePromptTemplate.from_template(system_template),
  MessagesPlaceholder('chat_history'),
  HumanMessagePromptTemplate.from_template('{content}')]
)

