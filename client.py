from openai import OpenAI
# client = OpenAI()

client = OpenAI(
    api_key=os.environ.get("CUSTOM_ENV_NAME"), 
)

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {role": "user", "content": "what is coding}
    ]
)

print(completion.choices[0].message.content)