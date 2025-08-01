from helpers.helpers import getDatabaseSession, status, getCurrentUser
from helpers.helpers import Session, py_DisplayProduct, py_Product, List, Union, Product, UUID, py_Seller
from helpers.helpers import Form, Depends, HTTPException, APIRouter, Response

router = APIRouter(prefix='/product', tags=["Products"])

@router.get('/fetch', response_model=Union[py_DisplayProduct, List[py_DisplayProduct]], status_code=status.HTTP_200_OK)
def fetchProducts(id: str = None, databaseSession: Session = Depends(getDatabaseSession), currentUser: py_Seller = Depends(getCurrentUser)):
    if id is not None: 
        print("Page Parameter with ID was found.")
        products = databaseSession.query(Product).filter(Product.id == id).first()
        print(products)
    else:
        products = databaseSession.query(Product).all()
        return [py_DisplayProduct.model_validate(p) for p in products]
    return py_DisplayProduct.model_validate(products)

@router.post('/create', status_code=status.HTTP_201_CREATED)
def createProduct(request: py_Product = Form(...), databaseSession: Session = Depends(getDatabaseSession), currentUser: py_Seller = Depends(getCurrentUser)):
    product = Product(name=request.name, description=request.description, price=request.price, sellerId=request.sellerId)
    databaseSession.add(product)
    databaseSession.commit()
    databaseSession.refresh(product)
    return {'message': 'Product data is committed to database successfully.'}

@router.delete('/delete/{id}', status_code=status.HTTP_202_ACCEPTED)
def deleteProduct(id: str, databaseSession: Session = Depends(getDatabaseSession), currentUser: py_Seller = Depends(getCurrentUser)):
    product = databaseSession.query(Product).filter(Product.id == id)
    if product.first() is None: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Product Not Found !')
    databaseSession.delete(product.first())
    databaseSession.commit()
    return {'message' : f'Product data with {id} is deleted from database successfully.'}

@router.put('/update/{id}', status_code=status.HTTP_202_ACCEPTED)
def updateProduct(response: Response, id: UUID, request: py_Product = Form(...), databaseSession: Session = Depends(getDatabaseSession), currentUser: py_Seller = Depends(getCurrentUser)):
    product = databaseSession.query(Product).filter(Product.id == id)
    if product.first() is None:
        response.status_code = status.HTTP_404_NOT_FOUND
        return {'message': f'Product ID : {id} was not found for updation.'}  
    product.update(dict(request), synchronize_session='auto')
    databaseSession.commit()
    return {'message' : f'Product data with {id} is updated in database successfully.'}