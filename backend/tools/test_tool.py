from tools.resume_tool import resume_tool

response = resume_tool.invoke(
    {"question": "Tell me about AI Catering Assistant"}
)

print(response)