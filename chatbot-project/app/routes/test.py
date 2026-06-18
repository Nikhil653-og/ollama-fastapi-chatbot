from app.schemas import issue_priority,issue_out,send_datas,received_datas
from app.storage import save_data,load_data
from fastapi import HTTPException,APIRouter,status
import uuid
router=APIRouter(prefix="/api/v1/test",tags=["test"])
@router.get("/test",response_model=list[issue_out])
def display():
    data=load_data()
    return data

@router.post("/test",response_model=issue_out,status_code=status.HTTP_201_CREATED)
def update_data(payload:received_datas):
    datas=load_data()
    new_updated_data={
        "id":str(uuid.uuid4()),
        "priority":issue_priority.low.value,
        "prompt":payload.prompt,
        "a":payload.a,
        "b":payload.b,
        "result":payload.a+payload.b
    }
    datas.append(new_updated_data)
    save_data(datas)
    return new_updated_data



