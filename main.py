from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from routes.reportsdefinition import reports_defintion_router
from routes.demo import demo_route
from routes.reportscreation import reports_creation_router
from configs.config import DEFAULT_LOCAL, LOCALES, MENU_STRUCTURE, templates

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
app.middleware("http")


async def add_process_time_header(request: Request, call_next):
    # This middleware ensures we can access 'lang' from the query params everywhere
    response = await call_next(request)
    return response


app.include_router(reports_defintion_router)
app.include_router(reports_creation_router)
app.include_router(demo_route)
