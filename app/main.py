from fastapi import FastAPI


def create_app():
    app = FastAPI(
        debug=True,
        docs_url="/swagger",
        title="Rag Service"
    )
    return app
