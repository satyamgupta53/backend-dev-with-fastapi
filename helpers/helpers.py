from .database import sessionLocal, engine, declarativeBase

# helper imports for other modules
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from fastapi import APIRouter, Form, Depends, HTTPException, status, Request, Response
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

from typing import List, Union, Tuple, Set, Dict
from datetime import datetime, timedelta
from uuid import uuid4, UUID

from models.schemas import Product as py_Product, Seller as py_Seller, DisplayProduct as py_DisplayProduct, DisplaySeller as py_DisplaySeller, SellerResponse as py_SellerResponse, LoginUser, JWTToken, TokenData
from models.models import Product, Seller

from passlib.context import CryptContext
from dotenv import load_dotenv; load_dotenv(".development.env"); import os

from jose import JWTError, jwt

SECRET_KEY= os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")

print(SECRET_KEY)

cryptContext = CryptContext(schemes=["bcrypt"], deprecated="auto")
oAuth2PasswordBearer = OAuth2PasswordBearer(tokenUrl="login")

def getDatabaseSession():
    databaseSession = sessionLocal()
    try: yield databaseSession
    finally: databaseSession.close()

def generateAccessToken(data: dict):
    to_encode = data.copy()
    expire = datetime.now() + timedelta(minutes=int(ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})

    encodedJWT = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encodedJWT

def getCurrentUser(jwtToken: str = Depends(oAuth2PasswordBearer)):
    credentialsException = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid Auth Credentials !",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token=jwtToken, key=SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentialsException
        tokenData = TokenData(username=username)
    except JWTError as err:
        raise credentialsException