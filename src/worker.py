import asgi

from fastapi import FastAPI
from workers import WorkerEntrypoint

app = FastAPI()


@app.get("/api/hello")
async def hello(name: str = "World"):
    return {"greeting": f"Hello, {name}!"}


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        return await asgi.fetch(app, request, self.env)
