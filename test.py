from fastapi import FastAPI

app= FastAPI()

@app.get("/")


def hello():
    return {" message ":"hello"}


app.get("/about")
def about():
    return {'about':"you are a good boy "}


app.get("/bye")
def about():
    return {'bye':"good bye "}


# ## use uvicorn
# #                       (  uvicorn test:app  )

