from services.data_service import DataService
from services.analysis_service import AnalysisService
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")

data_service = DataService()
analysis_service = AnalysisService(data_service)
