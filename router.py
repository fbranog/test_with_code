from fastapi import APIRouter

router = APIRouter(prefix='/test_from_code')

@router.get('/')
async def root():
    return {'message': 'Hello from test_from_code!'}
