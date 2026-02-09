from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def index():
    return {"message": "Hello, World!"}


# dynamic route
@app.get("/blog/{id}") 
def show(id: int):
    return {"data": id}


# query parameter
# ex- http://localhost:8000/blog?limit=10&published=true
@app.get('/blog')
def blogs(limit: int = 10, published: bool = True,sort: Optional[str] = None):
    if published:
        return {"data": f"blog limit: {limit} published: {published}"}
    else:
        return {"data": f"blog limit: {limit}"}  



# is route pr request krenge to error aayega because unpublished is string and id is int ,request phele hi match ho ja rha upe wale route se show function se aur waha int chaiyea
# Fast api runs the code line by line from top to bottom
# if we move this route above the dynamic route then it will work fine
@app.get("/blog/unpblished")
def unpublished():
    return {"data": "all unpublished blogs"} 



# here there is path parameter and query parameter both and fast api is smart enough to detect both itself ,we just need to accept it in the function
@app.get("/blog/{id}/comments")
def comments(id: int,limit: int = 10):
    return {"data": {"id": id}}


# post request

class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool] = None

@app.post("/blog")
def create_blog(blog: Blog):
    return {"data": f"Blog titled '{blog.title}' has been created.  "}







# # change the port number
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="127.0.0.1", port=9000)