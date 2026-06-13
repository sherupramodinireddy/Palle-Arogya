from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.analysis import router as analysis_router

app = FastAPI(
    title='Palle Arogya Backend',
    description='FastAPI backend for the rural healthcare assistant',
    version='1.0',
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(analysis_router, prefix='/api')


@app.get('/api/ping')
async def ping():
    return {'status': 'ok', 'message': 'Palle Arogya backend is running'}
