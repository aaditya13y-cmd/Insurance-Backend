from fastapi import APIRouter,Depends,HTTPException,status,Query
from sqlalchemy.orm import Session,joinedload
from typing import List,Optional
from app.database import get_db
from datetime import datetime
from app.models import User,Policy
from app.schemas import(
    PolicyCreate,
    PolicyUpdate,
    PolicyWithCustomer,
    PolicyResponse
)
from app.auth import get_current_user,require_role
import random
import string

router=APIRouter(prefix="/policies",tags=["Policies"])


def generate_policy_number()->str:
    year=datetime.now().year
    random_part=''.join(random.choices(string.ascii_uppercase)+string.digits,k=8)
    return f"POL-{year}-{random_part}"


@router.post("/",response_model=PolicyResponse,status_code=status.HTTP_201_CREATED)
def create_policy(
        policy:PolicyCreate,
        db:session=Depends(get_db),
        current_user:User=Depends(require_role(["admin","agent"]))         
    ):
    customer=db.query(User).filter(User.id==policy.customer_id).first()
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Customer with the id {policy.customer_id} not found"
        )

    policy_number=generate_policy_number()
    while db.query(Policy).filter(Policy.policy_number==policy_number).first():
        policy_number=generate_policy_number()
    
    db_policy=Policy(
        **policy.model_dump(),
        policy_number=policy_number
    )

    db.add(db_policy)
    db.commit()
    db.refresh(db_policy)


#-----------------------List Policies-------------------------#

@router.get("/",response_model=List[PolicyResponse])
def get_policies(
    customer_id:Optional[int]=Query(None,description="Filter by customerID"),
    policy_type:Optional[str]=Query(None,description="filter by type"),
    status:Optional[str]=Query(None,description="Filter By Status"),
    skip:int=Query(0,ge=0,description="Number of records to skip"),
    limit:int=Query(50,ge=1,le=100,description="Max recors to return"),
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    query=db.query(Policy)
    if current_user.role=="customer":
        query=query.filter(Policy.customer_id==current_user.id)

    if customer_id is not None:
        query=query.filter(Policy.customer_id==customer_id)
    if policy_type is not None:
         query=query.filter(Policy.policy_type==policy_type)
    
    if status is not None:
        query=query.filter(Policy.status==status)
    
    policies=query.offset(skip).limit(limit).all()
    return policies

@router.get("/{policy_id}",response_model=PolicyWithCustomer)




