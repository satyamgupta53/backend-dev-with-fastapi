from helpers.helpers import getDatabaseSession, status
from helpers.helpers import Session, py_DisplaySeller, py_Seller, List, Union, Seller, py_SellerResponse
from helpers.helpers import Form, Depends, HTTPException, APIRouter, Response, IntegrityError, UUID
from helpers.helpers import cryptContext;

router = APIRouter(
    prefix="/seller", 
    tags=["Sellers"]
)

@router.post("/create", status_code=status.HTTP_201_CREATED, response_model=py_SellerResponse)
def createSeller(response: Response, request: py_Seller = Form(...), databaseSession: Session = Depends(getDatabaseSession)):
    hashedPassword = cryptContext.hash(request.password)
    seller = Seller(username=request.username, emailAddress=request.emailAddress, password=hashedPassword)
    databaseSession.add(seller)
    try: 
        databaseSession.commit()
        databaseSession.refresh(seller)
    except IntegrityError as err:
        databaseSession.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or Email-Address already exists in the database."
        )
    return {
        "message": f"User with UUID : {seller.id} is successfully created !",
        "data": seller
    }

@router.delete("/delete/{id}", status_code=status.HTTP_202_ACCEPTED)
def deleteSeller(id: UUID, databaseSession: Session = Depends(getDatabaseSession)):
    seller = databaseSession.query(Seller).filter(Seller.username == id)
    if seller.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Seller Not Found !')
    databaseSession.delete(seller.first())
    databaseSession.commit()
    return {'message' : f'Seller profile with username : {id} is deleted from database successfully.'}