from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
import strawberry

fake_db = [
    {"id": 1, "name": "Krishna", "age": 22},
    {"id": 2, "name": "John", "age": 25},
]

app = FastAPI()

# GraphQL schema 

@strawberry.type
class User:
    id:int
    name:str
    age:int

@strawberry.type
class Query:

    @strawberry.field
    def user(self,id:int) -> User:

        for u in fake_db:
            if u["id"] == id:
                return User(**u)
         
        return "No user found"
    
schema = strawberry.Schema(query=Query)

graphQLapp = GraphQLRouter(schema=schema)

app = FastAPI()

app.include_router(graphQLapp,prefix="/graphql")
