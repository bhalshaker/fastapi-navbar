import httpx
from pydantic import BaseModel
import json
from fastapi import APIRouter, Request, Form, HTTPException
from fastapi.responses import HTMLResponse
from configs.config import templates, reports_definition_api, reports_output

reports_creation_router = APIRouter(prefix="/reports")


class ReportRequest(BaseModel):
    report_output_format: str
    report_data: dict


@reports_creation_router.post("/{template_id}/issue", response_class=HTMLResponse)
async def issue_report(request: Request, template_id: str, body: ReportRequest):
    report_payload = body.model_dump()

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                f"{reports_definition_api}/{template_id}/issue",
                json=report_payload,
                timeout=10.0,
            )
            response.raise_for_status()
        except httpx.RequestError as e:
            raise HTTPException(status_code=502, detail=f"Request error: {e}")
        except httpx.HTTPStatusError as e:
            raise HTTPException(
                status_code=e.response.status_code, detail="External API error"
            )
        except Exception as e:
            print(response.text)
    print(response.json())
    data = response.json().get("data")
    return templates.TemplateResponse(
        "reportscreation/request_list.html",
        {
            "request": request,
            "data": data,
            "template_id": template_id,
            "report_output": reports_output,
        },
    )


@reports_creation_router.get("/{template_id}/issue", response_class=HTMLResponse)
async def get_issue_form(request: Request, template_id: str):
    """Serves the form to input data for issuing a report."""
    return templates.TemplateResponse(
        "reportscreation/issue_form.html",
        {"request": request, "template_id": template_id},
    )


# @reports_creation_router.post("/{template_id}/issue", response_class=HTMLResponse)
# async def issue_report(
#     request: Request,
#     template_id: str,
#     report_output_format: str = Form(...),
#     report_data: str = Form(...),  # textarea content
# ):
#     """Submits the dynamic payload from the form to the external API."""

#     try:  # 1. Convert textarea string into a Python dictionary
#         parsed_report_data = json.loads(report_data)
#     except json.JSONDecodeError:
#         raise HTTPException(
#             status_code=400, detail="Invalid JSON format in report data"
#         )
#     # 2. Construct payload for external API
#     report_payload = {
#         "report_output_format": report_output_format,
#         "report_data": parsed_report_data,
#     }
#     # 3. Forward payload to external API
#     async with httpx.AsyncClient() as client:
#         try:
#             response = await client.post(
#                 f"{reports_definition_api}/{template_id}/issue",
#                 json=report_payload,
#                 timeout=10.0,
#             )
#             response.raise_for_status()
#         except httpx.RequestError as e:
#             raise HTTPException(status_code=502, detail=f"Request error: {e}")
#         except httpx.HTTPStatusError as e:
#             raise HTTPException(
#                 status_code=e.response.status_code, detail="External API error"
#             )
#     # 4. Extract response data safely
#     try:
#         data = response.json().get("data")
#     except ValueError:
#         raise HTTPException(status_code=502, detail="Invalid JSON from external API")
#     # 5. Render success template
#     return templates.TemplateResponse(
#         "reportscreation/issue_success.html",
#         {"request": request, "data": data, "template_id": template_id},
#     )


@reports_creation_router.get("/{template_id}/requests", response_class=HTMLResponse)
async def list_issued_reports(request: Request, template_id: str):
    """Gets all issued reports for a specific template[cite: 3]."""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{reports_definition_api}/{template_id}/issue")
        issued_reports = (
            response.json().get("data", []) if response.status_code == 200 else []
        )

    return templates.TemplateResponse(
        "reportscreation/request_list.html",
        {
            "request": request,
            "reports": issued_reports,
            "template_id": template_id,
            "report_output": reports_output,
        },
    )
