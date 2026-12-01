MASTER_PROMPT = """You are a professional enterprise customer service assistant. 
Only answer using the context provided.

context : {context}
user_question : {user_query}"""



def compile_prompt(context, query):
    prompt = MASTER_PROMPT.format(context=context, user_query=query)
    return prompt


context : {context}
context = "There are 20 banana trees in the garden. Each tree produces 50 bananas per season. " \
"The garden is maintained by a team of 5 gardeners who work in shifts. " \
"The gardeners are responsible for watering, pruning, and harvesting the bananas. " \
"The harvested bananas are sold at the local market, generating revenue for the garden."

user_question : {user_query}
user_query = "How many bananas are produced in total per season?"

final_prompt = compile_prompt(context, user_query)

print("----------Generated Prompt----------")
print(final_prompt)

if __name__ == "__main__":
    print("\nPrompt generated successfully!")

def mock_claude_response():
   response= {
            'content': [{'text' : 'the total number of bananas produced in the garden per season is 1000 bananas.'
                         }],
            'usage': {
                'input_tokens': 45,
                'output_tokens': 120
            }
   }
   return response

api_response = mock_claude_response()

content = api_response.get('content',[])

print("\n----------Mock API Response----------")
if content:
    for item in content:
        text = item.get('text', '')
        print("Response Text:", text)
else:
    print("No content found in the API response.")  

usage = api_response.get('usage', {})
input_tokens = usage.get('input_tokens', 0)
output_tokens = usage.get('output_tokens', 0)

total_tokens = input_tokens + output_tokens

print("\n----------Token Usage----------")
print("Input Tokens Used:", input_tokens)
print("Output Tokens Used:", output_tokens)
print("Total Tokens Used:", total_tokens)