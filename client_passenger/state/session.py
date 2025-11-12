from dataclasses import field, dataclass
from typing import Optional, Any, Dict
    
@dataclass
class session:
    email: str=""
    token:str = None
    last_search: Dict[str,Any]= field(default_factory=dict)
    current_chat: Optional[Dict[str, Any]]=None

    def set_email(self, email:str) :
        self.email=email

    def set_token(self, token: Optional[str]):
        self.token=token
    
    def remember_search( self,
                        origin: str,
                        destination:str,
                        time_from: str,
                        time_to: str,
                        min_rating: float= 0.0):
        
        self.last_search = {"origin": origin,
                         "destination": destination,
                         "time_from": time_from,
                         "time_to" : time_to,
                         "min_rating": min_rating,
                         }
    def set_current_chat(self, thread_id: str):
        self.current_chat={ "thread_id": thread_id}

    def clear_chat(self):
        self.current_chat=None

SESSION = session()
        
