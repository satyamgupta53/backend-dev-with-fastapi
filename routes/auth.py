from helpers.helpers import getDatabaseSession, status, generateAccessToken
from helpers.helpers import Session, py_DisplaySeller, py_Seller, List, Union, Seller, py_SellerResponse, LoginUser, JWTToken, TokenData, OAuth2PasswordRequestForm
from helpers.helpers import Form, Depends, HTTPException, APIRouter, Response, IntegrityError, UUID
from helpers.helpers import cryptContext

router = APIRouter(
    prefix="/login",
    tags=["Authentication"]
)

@router.post("/", response_model=JWTToken)
def login(request: OAuth2PasswordRequestForm = Depends(), databaseSession: Session = Depends(getDatabaseSession)):
    user = databaseSession.query(Seller).filter(Seller.username == request.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Username not found or invalid user !"
        )
    
    if not cryptContext.verify(request.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Either username or password is wrong !"
        )
    
    accessToken = generateAccessToken(
        data = {
            "sub": user.username
    })

    return {"accessToken" : accessToken, "tokenType": "bearer"}
