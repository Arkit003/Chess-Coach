from groq import Groq
from dotenv import load_dotenv
import os 

from src.llm.prompts import userprompt,commentryprompt

load_dotenv()




class ChessLLM:
    def __init__(self,userprompt:str,commentryprompt:str):
        self.api_key=os.getenv("GROQ_API_KEY")
        self.client=Groq(api_key=self.api_key)
        self.model="openai/gpt-oss-120b"
        self.user_prompt=userprompt
        self.commentry_prompt=commentryprompt

    def commentry(self,fen:str,top_moves,threat_analysis,move_played:str)->str:
        completion = self.client.chat.completions.create(
            model=self.model,
            messages=[
            {   
                "role":"system",
                "content":self.commentry_prompt,
            },
            {
                "role": "user",
                "content": self.user_prompt.format(
                    move_played=move_played,
                    fen=fen,
                    top_moves=top_moves,
                    threat_analysis=threat_analysis
                )

            }
            ],
            temperature=0.6,
            max_completion_tokens=4096,
            top_p=0.95,
            reasoning_effort="high",
            stream=False,
            stop=None
    )

        # for chunk in completion:
        #     print(chunk.choices[0].delta.content or "", end="")
        return completion.choices[0].message.content.strip()

    
# if __name__=="__main__":
#     chess_llm=ChessLLM(userprompt,commentryprompt)
#     #testing code 
#     commmentry=chess_llm.commentry(
#         fen = "rnbqkbnr/pppppppp/8/8/4P3/8/PPPP1PPP/RNBQKBNR b KQkq - 0 1",

#         top_moves = [
#         {"move": "e7e5", "score": 23},
#         {"move": "c7c5", "score": 18},
#     ],

#     threat_analysis = {
#         "threat_detected": True,
#         "threatning_move": "d8h4",
#         "changed_cp": -180,
#     }
#     )


#     print(commmentry)