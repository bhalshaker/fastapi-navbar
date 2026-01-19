from fastapi.templating import Jinja2Templates
from fastapi import Request

DEFAULT_LOCAL = "en"
LOCALES = {
    "en": {
        "dir": "ltr",
        "boot_css": "https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css",
        "breadcrumb_home": "Home",
        "sections": {
            "reportsDefinition": "Reports Definition",
            "reportsCreation": "Reports Creation",
        },
        "links": {
            "reportsDefinitionList": "Report Definitions List",
            "analytics": "Analytics",
            "profile": "User Profile",
            "account": "Account Details",
        },
    },
    "ar": {
        "dir": "rtl",
        "boot_css": "https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.rtl.min.css",
        "breadcrumb_home": "الرئيسية",
        "sections": {
            "reportsDefinition": "تعريف التقارير",
            "reportsCreation": "إنشاء التقارير",
        },
        "links": {
            "reportsDefinitionList": "قائمة تعريف التقارير",
            "analytics": "التحليلات",
            "profile": "ملف المستخدم",
            "account": "تفاصيل الحساب",
        },
    },
}


MENU_STRUCTURE = [
    {
        "id": "dash-section",
        "title_key": "reportsDefinition",
        "icon": "bi-speedometer2",
        "links": [
            {"path": "/", "label_key": "reportsDefinitionList", "icon": "bi-house"},
        ],
    },
    {
        "id": "settings-section",
        "title_key": "reportsCreation",
        "icon": "bi-gear",
        "links": [
            {"path": "/profile", "label_key": "profile", "icon": "bi-person"},
            {"path": "/account", "label_key": "account", "icon": "bi-wallet2"},
        ],
    },
]
# Define once
templates = Jinja2Templates(directory="templates")


def get_template_context(request: Request):
    """
    Logic to determine the current locale and global variables.
    """
    lang = request.query_params.get("lang", DEFAULT_LOCAL)
    locale = LOCALES.get(lang, LOCALES[DEFAULT_LOCAL])

    return {
        "t": locale,
        "menu": MENU_STRUCTURE,
        "current_lang": lang,
        "current_path": request.url.path,
    }


# Assign the global context to Jinja
templates.env.globals.update(get_context=get_template_context)
reports_definition_api = "http://localhost:3000/reports"
reports_output = "http://localhost:3000/output"
