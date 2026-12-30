import uuid
from pydantic import BaseModel, Field, UUID4
import networkx as nx

from enum import Enum, auto

Root = "Root"

G = nx.DiGraph()
G.add_node(Root)


class VERB(Enum):
    GET = auto()
    POST = auto()
    PUT = auto()
    DELETE = auto()


class User(BaseModel):
    id: UUID4 = Field(default_factory=uuid.uuid4)
    name:str = Field(description="name of the user")


class Endpoint_Node(BaseModel):
    id: UUID4 = Field(default_factory=uuid.uuid4)
    endpoint: str = Field(
        description="Endpoint", examples=["/api/user", "/api/endpoints"]
    )


def add_user(user: User):
    G.add_edge(Root, user.id)
    # add 4 verbs just after adding user root
    for verb in VERB:
        G.add_edge(user.id, verb)
    return user.id


def add_endpoint(id:str, Verb: VERB, Endpoint: Endpoint_Node):
    print("Add endpoint is called")
    for u in G.successors(Root):
        if str(u) == id:
            for v in G.successors(u):
                if v.value == Verb.value:
                    print(Endpoint.endpoint)
                    print(v)
                    G.add_edge(v, Endpoint.endpoint)
                    


def search_Endpoint(User: User, Verb: VERB, Endpoint):
    for u in G.successors(Root):
        if u.id == User.id:
            for v in G.successors(u.id):
                if v == Verb:
                    for ep in G.successors(v):
                        return ep.endpoint == Endpoint
    
#returns all endpoints of a user                
def all_endpoints(id:str):
    all = []
    get = []
    post = []
    put = []
    delete = []
     
    for u in G.successors(Root):
        if str(u) == id:
            for v in G.successors(u):
                if v.value == 1:
                    for ep in G.successors(v):
                        get.append(ep)
                elif v.value == 2:
                    for ep in G.successors(v):
                        post.append(ep)
                elif v.value == 3:
                    for ep in G.successors(v):
                        put.append(ep)
                elif v.value == 4:
                    for ep in G.successors(v):
                        delete.append(ep)
    
    all.append(get)
    all.append(post)
    all.append(put)
    all.append(delete)
    
    return all
 
            
