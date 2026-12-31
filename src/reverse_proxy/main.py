import hashlib
from fastapi import FastAPI,Depends,Request,Body
from fastapi.responses import JSONResponse
from reverse_proxy.schema import (
    Endpoint_Node,
    VERB,
    User_Node,
)
from reverse_proxy.redis_client import lifespan
import redis.asyncio

app = FastAPI(lifespan=lifespan)

def get_redis(request: Request):
    return request.app.state.redis

#health check
@app.get("/")
def health():
    return JSONResponse(status_code=200 , content={"message" : "Ok"})

@app.post("/api/create/user")
async def create_user(name:str = Body(...,embed=True),
                      r:redis.asyncio.Redis = Depends(get_redis)) -> JSONResponse:
    
    user = User_Node(name = name)
    
    key = f"loom:user:{str(user.id)}"

    await r.set(key,user.model_dump_json())
    
    print(id)
    
    return JSONResponse(status_code=200 , content={
                        "message" : "Successful",
                        "name" : user.name,
                        "user_id":str(user.id)
                    })


#endpoint routes 
#returns all routes of an user
@app.post("/api/endpoint")
async def get_endpoints(id:str = Body(...,embed=True) , r:redis.asyncio.Redis = Depends(get_redis)):
    #getting user
    raw = await r.get(f"loom:user:{id}")
    print(raw)
    if raw:
        user = User_Node.model_validate_json(raw)
    else:
        return JSONResponse(status_code=404 , content={
            "Message" : "User not found"
        })
    
    
    data = {"GET":[] , "POST":[] , "PUT":[] , "PATCH":[] ,"DELETE":[]}
    for ep in user.endpoints:
        entry = {"endpoint_id":{},"endpoint" : {} , "upstream_url" : {}}
        if ep.verb.value == 1 :
            entry["endpoint_id"] = ep.id
            entry["endpoint"] = ep.endpoint
            entry["upstream_url"] = ep.upstream_url
            data["GET"].append(entry)
        elif ep.verb.value == 2:
            entry["endpoint_id"] = ep.id
            entry["endpoint"] = ep.endpoint
            entry["upstream_url"] = ep.upstream_url
            data["POST"].append(entry)
        elif ep.verb.value == 3:
            entry["endpoint_id"] = ep.id
            entry["endpoint"] = ep.endpoint
            entry["upstream_url"] = ep.upstream_url
            data["PUT"].append(entry)
        elif ep.verb.value == 4:
            entry["endpoint_id"] = ep.id
            entry["endpoint"] = ep.endpoint
            entry["upstream_url"] = ep.upstream_url
            data["PATCH"].append(entry)
        elif ep.verb.value == 5:
            entry["endpoint_id"] = ep.id
            entry["endpoint"] = ep.endpoint
            entry["upstream_url"] = ep.upstream_url
            data["DELETE"].append(entry)
            
        
    if data :
        return JSONResponse(status_code=200,
                     content={
                         "message" : "successful",
                         "endpoints" : data
                     })
    else:
        return JSONResponse(status_code=404,content={
            "message" : "No end points found"
        })
    

#creates new route
@app.post("/api/create/endpoint")
async def add_ep(id:str = Body(...,embed=True),
                 verb:VERB = Body(...,embed=True),
                 ep:str=Body(...,embed=True),
                 upstream_url : str = Body(...,embed=True),
                 r:redis.asyncio.Redis = Depends(get_redis)):
           #fetching the user
            raw = await r.get(f"loom:user:{id}")
            if raw:
               user = User_Node.model_validate_json(raw)
            else:
                return JSONResponse(status_code=400,content={
                    "message" : "user not found"
                })
            
            endpoint = Endpoint_Node(endpoint=ep,upstream_url=upstream_url, verb=verb)
            
            user.endpoints.append(endpoint)
            res = await r.set(f"loom:user:{id}",user.model_dump_json())
            
            if res:
               return JSONResponse(status_code = 200,content={
                   "message" : "Successful",
                   "endpoint-id" : str(endpoint.id)
               })
            else:
               return JSONResponse(status_code = 404 , content={
                   "message" : "unsuccessful"
               })
               
# #delete route
# @app.delete("/api/delete/endpoint")
# async def delete_ep(user_id:str = Body(... , embed=True),
#                           e_id:str = Body(... , embed=True),
#                           v:VERB = Body(...,embed=True),
#                           r:redis.asyncio.Redis = Depends(get_redis)):
#     key_id = await r.get(user_id)
#     if key_id is None:
#         return JSONResponse(status_code=400 , content={"message" : "User not found"})
#     key_id = key_id.decode("utf-8")
#     res = await remove_endpoint(
#         r=r,
#         user_id=key_id,
#         endpoint_id=e_id,
#         verb=v,
#         )
#     if res:
#         return JSONResponse(status_code=200 , content={"message" : "successful"})
#     else:
#         return JSONResponse(status_code=404 , content={"message" : "unsuccessful"})
    
