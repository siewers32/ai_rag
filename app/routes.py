from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from controllers.extract_controller import extract_controller
from fastapi import File, UploadFile
from controllers.vector_controller import vector_controller # Nieuwe import

router = APIRouter()

# Vertel FastAPI waar de templates staan
templates = Jinja2Templates(directory="templates")

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    # We geven 'request' verplicht mee, en 'message' als variabele voor de template
    return templates.TemplateResponse(
        request=request, name="index.html", context={"message": "Hello World!"}
    )

@router.get("/test", response_class=HTMLResponse)
async def test(request: Request):
    # We geven 'request' verplicht mee, en 'message' als variabele voor de template
    return templates.TemplateResponse(
        request=request, name="index.html", context={"message": "Hello World!"}
    )

@router.get("/test2", response_class=HTMLResponse)
async def test2(request: Request):
    # We geven 'request' verplicht mee, en 'message' als variabele voor de template
    return templates.TemplateResponse(
        request=request, name="index.html", context={"message": "Hello World!"}
    )



@router.get("/extract", response_class=HTMLResponse)
async def get_extract_form(request: Request):
    return templates.TemplateResponse(request=request, name="extract.html", context={})

@router.post("/extract", response_class=HTMLResponse)
async def post_extract(request: Request, file: UploadFile = File(...)):
    filename = await extract_controller.process_and_save(file)
    return templates.TemplateResponse(
        request=request, 
        name="extract.html", 
        context={"filename": filename}
    )


# ... je bestaande /extract routes ...

@router.get("/vectorize/{filename}", response_class=HTMLResponse)
async def vectorize_file(request: Request, filename: str):
    try:
        # We roepen de nieuwe methode in de controller aan
        num_chunks = await vector_controller.embed_and_store(filename)
        
        return templates.TemplateResponse(
            request=request, 
            name="vector_status.html", 
            context={
                "filename": filename, 
                "chunks": num_chunks,
                "success": True
            }
        )
    except Exception as e:
        return templates.TemplateResponse(
            request=request, 
            name="vector_status.html", 
            context={
                "filename": filename, 
                "error": str(e),
                "success": False
            }
        )