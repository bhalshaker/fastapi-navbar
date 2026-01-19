from fastapi import APIRouter, Request, Form, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
from configs.config import (
    templates,
    reports_definition_api,
    LOCALES,
    DEFAULT_LOCAL,
    MENU_STRUCTURE,
)

demo_route = APIRouter(prefix="/demo")


@demo_route.get("/", response_class=HTMLResponse)
@demo_route.get("/analytics", response_class=HTMLResponse)
@demo_route.get("/profile", response_class=HTMLResponse)
@demo_route.get("/account", response_class=HTMLResponse)
async def dynamic_router(request: Request, lang: str = DEFAULT_LOCAL):
    locale = LOCALES.get(lang, LOCALES[DEFAULT_LOCAL])
    current_path = request.url.path

    # Map paths to template filenames
    template_map = {
        "/": "summary.html",
        "/analytics": "analytics.html",
        "/profile": "profile.html",  # Create these files as needed
        "/account": "account.html",
    }
    target_template = template_map.get(current_path, "summary.html")

    # Breadcrumb logic
    active_section_label = ""
    active_link_label = ""
    for section in MENU_STRUCTURE:
        for link in section["links"]:
            if link["path"] == current_path:
                active_section_label = locale["sections"][section["title_key"]]
                active_link_label = locale["links"][link["label_key"]]

    return templates.TemplateResponse(
        target_template,
        {
            "request": request,
            "t": locale,
            "current_lang": lang,
            "menu": MENU_STRUCTURE,
            "current_path": current_path,
            "breadcrumb": {"section": active_section_label, "link": active_link_label},
        },
    )
