import httpx
from fastapi import APIRouter, Request, Form, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse
from configs.config import templates, reports_definition_api

reports_defintion_router = APIRouter(prefix="/reportsdefinition")


@reports_defintion_router.get("/", response_class=HTMLResponse)
async def list_reports(request: Request):
    reports = []
    # 2. Forward to the external REST API
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{reports_definition_api}")
        if response.status_code == 200:
            reports = response.json()["data"]
    # Use the shared templates object
    return templates.TemplateResponse(
        "definetemplate/list.html", {"request": request, "reports": reports}
    )


@reports_defintion_router.post("/", response_class=HTMLResponse)
async def create_report(request: Request, file: UploadFile = File(...)):
    # 1. Prepare the file and data to forward
    file_content = await file.read()
    files = {"file": (file.filename, file_content, file.content_type)}

    # 2. Forward to the external REST API
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{reports_definition_api}", data={"template_file_type": "odf"}, files=files
        )
        print(response.text)

    if response.status_code != 201:
        raise HTTPException(status_code=500, detail="External API failed")

    # 3. External API returns JSON; we turn it into an HTMX fragment
    report_data = response.json()
    return templates.TemplateResponse(
        "definetemplate/partials/report_row.html",
        {"request": request, "report": report_data},
    )


# routes/reportsdefinition.py


@reports_defintion_router.patch("/{report_id}", response_class=HTMLResponse)
async def update_report(request: Request, report_id: str, file: UploadFile = File(...)):
    # 1. Prepare the file and data to forward
    file_content = await file.read()
    files = {"file": (file.filename, file_content, file.content_type)}
    async with httpx.AsyncClient() as client:
        # Match your external API endpoint logic
        response = await client.patch(
            f"{reports_definition_api}/{report_id}",
            data={"template_file_type": "odf"},
            files=files,
        )

    if response.status_code == 200:
        # External API usually returns the updated object in 'data'
        updated_data = response.json().get("data", response.json())
        return templates.TemplateResponse(
            "definetemplate/partials/report_row.html",
            {"request": request, "report": updated_data},
        )
    raise HTTPException(status_code=400, detail="Update failed")


@reports_defintion_router.delete("/{report_id}")
async def delete_report(report_id: str):
    async with httpx.AsyncClient() as client:
        # Correct path for deletion
        response = await client.delete(f"{reports_definition_api}/{report_id}")

    if response.status_code not in [200, 204]:
        raise HTTPException(status_code=500, detail="Delete failed")

    return ""  # Returns empty so HTMX removes the row


@reports_defintion_router.get("/{report_id}/edit", response_class=HTMLResponse)
async def get_edit_modal(request: Request, report_id: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{reports_definition_api}/{report_id}")
        if response.status_code == 200:
            report_data = response.json()["data"]
            return templates.TemplateResponse(
                "definetemplate/partials/edit_modal.html",
                {"request": request, "report": report_data},
            )
    raise HTTPException(status_code=404)


@reports_defintion_router.get("/create", response_class=HTMLResponse)
async def get_create_modal(request: Request):
    return templates.TemplateResponse(
        "definetemplate/partials/create_modal.html", {"request": request}
    )
