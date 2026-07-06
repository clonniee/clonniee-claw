from openai import OpenAI
from dotenv import load_dotenv
# from clonniee_claw.tool.Tools import readFile,createFile
from clonniee_claw.tool.toolsInfo import tools,all_tools
from rich.console import Console 
import os 
import json

load_dotenv()

client = OpenAI(

    api_key = os.getenv("APi_key"),
    base_url=os.getenv("url")
)

Model = os.getenv("Model")
console = Console()
Tools = tools

def AgentMode(system_config: str = "You are a helpful assitant, Answer in short till told implicitly."):
    
    messages=[
        {
            "role": "system",
            "content": system_config
        }
    ]

    while True:

        user_inp = input("Enter your query! or Press 'q' for exit : ")

        if user_inp == "q" :
            return 


        console.print(f"[bold red] (•_•) : {user_inp} [/bold red]")

        messages.append({"role":"user", "content":user_inp})

        response = client.chat.completions.create(
            model  = Model,
            messages = messages,
            tools = Tools,
            tool_choice="auto"          
                )
        
        resp = response.choices[0].message

        if resp.tool_calls :
            # while (resp.tool_calls) :    
                tool_call = resp.tool_calls[0]
                args = json.loads(tool_call.function.arguments)
                result = all_tools[tool_call.function.name](**args)
                messages.append(resp)
                messages.append({
                    "role" : "tool",
                    "tool_call_id" : tool_call.id,
                    "name" : tool_call.function.name,
                    "content" : result
                })

                response = client.chat.completions.create(
                model  = Model,
                messages = messages,
                tools = Tools,
                tool_choice="auto"          
                    )

            

        bot_resp = response.choices[0].message.content

        console.print(f"[bold yellow] ^_^ : {bot_resp} [/bold yellow]")

        messages.append({"role":"assistant", "content":bot_resp})

