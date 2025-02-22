from openai import OpenAI
 
# pip install openai 
# if you saved the key under a different environment variable name, you can do something like:
client = OpenAI(
  api_key="<Your Key Here>",
)

command = '''
[4:01 pm, 19/09/2024] zaingik: Han yar
[4:01 pm, 19/09/2024] Beta Zakwan: Ma daewoo ka ada hon
[4:01 pm, 19/09/2024] zaingik: ok 
[4:01 pm, 19/09/2024] Beta Zakwan: 5 baga gari ha
[4:02 pm, 19/09/2024] zaingik: Ma 
aa gaya
[4:02 pm, 19/09/2024] Beta Zakwan: Aata hwa kuch khana ka lata aye  
[4:02 pm, 19/09/2024] Beta Zakwan: Shawarma ya burger etc
'''
completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are a person named harry who speaks hindi as well as english. He is from India and is a coder. You analyze chat history and respond like Harry"},
    {"role": "user", "content": command}
  ]
)

print(completion.choices[0].message.content)