from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def health_check():


if __name__ == "__main__":
    app.