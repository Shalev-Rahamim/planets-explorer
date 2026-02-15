from fastapi import APIRouter, Request
from dependencies import templates, analysis_service

router = APIRouter()

# Home Route
@router.get("/")
async def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})

# Questions Menu
@router.get("/questions")
async def questions_page(request: Request):
    questions_list = analysis_service._get_questions_list() 
    return templates.TemplateResponse(
        "questions.html",
        {
            "request": request,
            "questions_list": questions_list,
            "result": None,
            "current_id": None,
        },
    )

# Question Analysis
@router.get("/questions/{question_id}")
async def question_result(request: Request, question_id: int):
    questions_list = analysis_service._get_questions_list()

    output = analysis_service._run_question(question_id)
    result = None

    if output:
        title, description, table_html, plot_filename = output
        result = {
            "title": title,
            "description": description,
            "table_html": table_html,
            "plot_filename": plot_filename,
        }

    return templates.TemplateResponse(
        "questions.html",
        {
            "request": request,
            "questions_list": questions_list,
            "result": result,
            "current_id": question_id,
        },
    )

@router.get("/travel")
async def travel_agent(request: Request):
    deal = analysis_service.get_funny_travel_recommendation()
    return templates.TemplateResponse("travel.html", {"request": request, "deal": deal})