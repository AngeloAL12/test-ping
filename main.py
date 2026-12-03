from fastapi import FastAPI, Response

app = FastAPI()


@app.get("/ping")
def ping(response: Response) -> dict[str, bool]:
    response.headers["Cache-Control"] = "no-store"
    return {"ok": True}