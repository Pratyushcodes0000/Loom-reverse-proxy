import hashlib
from fastapi import FastAPI,Depends,Request,Body
from fastapi.responses import JSONResponse
from reverse_proxy.map import Endpoint_Node,add_user , User , VERB,add_endpoint,all_endpoints
from reverse_proxy.redis_client import lifespan
import uuid
import asyncio
import redis.asyncio

app = FastAPI(lifespan=lifespan)

user_array = []

def get_redis(request: Request):
    return request.app.state.redis

@app.get("/")
def health():
    return JSONResponse(status_code=200 , content={"message" : "Ok"})

@app.post("/api/create/user")
async def create_user(name:str = Body(...),r:redis.asyncio.Redis = Depends(get_redis)) -> JSONResponse:
    user = User(name = name)
    #storing the user
    id = user.id
    hashed_name = hashlib.sha256(user.name.encode("utf-8")).hexdigest()
    await r.set(hashed_name,str(id))
    user_array.append(hashed_name)
    #add user to graph    
    add_user(user)

    print(user.name)
    print(hashed_name)
    print(id)
    
    return JSONResponse(status_code=200 , content={
                        "message" : "Successful",
                        "user_id":hashed_name
                    })
    
@app.post("/api/endpoint")
async def get_endpoints(id:str = Body(...,embed=True) , r:redis.asyncio.Redis = Depends(get_redis)):
    key_id = await r.get(id)
    if key_id is None:
     return JSONResponse(status_code=404, content={"message": "User not found"})
    key_id = key_id.decode("utf-8")
    print(key_id)
    res = all_endpoints(key_id)
    
    if res :
        return JSONResponse(status_code=200,
                     content={
                         "message" : "successful",
                         "list" : res
                     })
    else:
        return JSONResponse(status_code=404,content={
            "message" : "No end points found"
        })
    

@app.post("/api/create/endpoint")
async def add_ep(id:str = Body(...) , verb:VERB = Body(...),ep:str=Body(...) , r:redis.asyncio.Redis = Depends(get_redis)):
           print(id)
           key_id = await r.get(id)
           key_id = key_id.decode("utf-8")
           print(key_id)
           print(type(key_id))
           endpoint = Endpoint_Node(endpoint=ep)
           print(ep)
           print(verb.value)
           print(id)
           add_endpoint(key_id,verb,endpoint)
           

        
    

           
    
